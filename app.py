import os
import time
import requests
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
import PyPDF2

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent"

# Prompts Configuration
PROMPTS = {
    'summary': """You are an experienced technical recruiter.
Summarize the following resume in 5–6 bullet points.
Focus on:
- Core technical skills
- Experience level
- Key strengths
- Suitable job roles

Resume text:
{resume_text}

Provide only the bullet points, no additional text.""",

    'skills': """Extract all technical skills from the resume below.
Group them under:
- Programming Languages
- Frameworks & Libraries
- Tools & Platforms
- Cloud / DevOps (if any)
- Other Relevant Skills

Return the output in clean bullet points only.

Resume text:
{resume_text}""",

    'job_match': """You are an HR analyst.
Compare the resume below with the following job role:
"{job_role}"

Evaluate the candidate on:
- Python proficiency (or relevant language for the role)
- Problem-solving ability
- Project experience
- Industry readiness

Give:
1. A match percentage (0–100)
2. 3 strengths
3. 3 improvement areas
4. Final hiring recommendation (Yes / Maybe / No)

Resume text:
{resume_text}

Format your response clearly with sections.""",

    'skill_gaps': """You are a senior software engineer mentoring a candidate.
Based on the resume below, list:
- Missing skills required for a {job_role}
- Recommended next learning steps (max 5)
- One project idea to improve employability

Resume text:
{resume_text}

Format your response clearly with sections.""",

    'ats_score': """Act as an Applicant Tracking System (ATS).
Score this resume for the role "{job_role}".

Output:
- ATS Score (0–100)
- Keyword match analysis
- Resume optimization suggestions (max 5)

Resume text:
{resume_text}

Format your response clearly with sections."""
}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(pdf_path):
    """Extract text from PDF file"""
    try:
        text = ""
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            for page in pdf_reader.pages:
                text += page.extract_text()
        return text
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"

def call_gemini_api(prompt, max_retries=5):
    """Call Gemini API with robust retry logic and exponential backoff"""
    headers = {"Content-Type": "application/json"}
    payload = {
        "contents": [{"parts": [{"text": prompt}]}]
    }
    
    url = f"{GEMINI_API_URL}?key={GEMINI_API_KEY}"
    
    # Base wait time for exponential backoff (seconds)
    base_wait_time = 2
    
    for attempt in range(max_retries):
        try:
            # Timeout increased to 60s for long analyses
            response = requests.post(url, headers=headers, json=payload, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                if 'candidates' in result and result['candidates']:
                    return result['candidates'][0]['content']['parts'][0]['text']
                else:
                    return "Error: API returned an empty response."
            
            # Retry on transient errors (Overloaded, Rate Limit, Server Errors)
            elif response.status_code in [429, 500, 502, 503, 504]:
                wait_time = base_wait_time * (2 ** attempt)  # 2, 4, 8, 16...
                print(f"API Busy ({response.status_code}). Retrying in {wait_time}s... (Attempt {attempt + 1}/{max_retries})")
                time.sleep(wait_time)
                continue
                
            else:
                return f"API Error: {response.status_code} - {response.text}"
        
        except requests.exceptions.Timeout:
            wait_time = base_wait_time * (2 ** attempt)
            print(f"Request timeout. Retrying in {wait_time}s... (Attempt {attempt + 1}/{max_retries})")
            time.sleep(wait_time)
            continue
            
        except Exception as e:
            return f"Error calling Gemini API: {str(e)}"
    
    return "Error: Service is currently experiencing high traffic. Please try again in 2 minutes."

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_resume():
    """Handle resume upload and analysis"""
    try:
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        job_role = request.form.get('job_role', 'Python Developer Intern')
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'Only PDF files are allowed'}), 400
        
        # Save file temporarily
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text
        resume_text = extract_text_from_pdf(filepath)
        
        # Clean up file immediately
        if os.path.exists(filepath):
            os.remove(filepath)
            
        if resume_text.startswith("Error"):
            return jsonify({'error': resume_text}), 500
        
        # Generate analyses
        results = {
            'summary': call_gemini_api(PROMPTS['summary'].format(resume_text=resume_text)),
            'skills': call_gemini_api(PROMPTS['skills'].format(resume_text=resume_text)),
            'job_match': call_gemini_api(PROMPTS['job_match'].format(resume_text=resume_text, job_role=job_role)),
            'skill_gaps': call_gemini_api(PROMPTS['skill_gaps'].format(resume_text=resume_text, job_role=job_role)),
            'ats_score': call_gemini_api(PROMPTS['ats_score'].format(resume_text=resume_text, job_role=job_role)),
            'job_role': job_role
        }
        
        return jsonify(results), 200
    
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)