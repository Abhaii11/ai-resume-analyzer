import os
import json
import time
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv
import PyPDF2
import requests

load_dotenv()

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'pdf'}
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent"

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

def call_gemini_api(prompt, max_retries=3):
    """Call Gemini API with the given prompt and retry logic"""
    headers = {
        "Content-Type": "application/json",
    }
    
    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "text": prompt
                    }
                ]
            }
        ]
    }
    
    url = f"{GEMINI_API_URL}?key={GEMINI_API_KEY}"
    
    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            
            if response.status_code == 200:
                result = response.json()
                return result['candidates'][0]['content']['parts'][0]['text']
            
            elif response.status_code == 503:
                # Service unavailable - retry with exponential backoff
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt  # 1, 2, 4 seconds
                    print(f"API overloaded (503). Retrying in {wait_time} seconds... (Attempt {attempt + 1}/{max_retries})")
                    time.sleep(wait_time)
                    continue
                else:
                    return f"API Error: Service temporarily unavailable. Please try again in a few moments."
            
            elif response.status_code == 429:
                # Rate limited - retry with longer backoff
                if attempt < max_retries - 1:
                    wait_time = 5 * (attempt + 1)  # 5, 10, 15 seconds
                    print(f"Rate limited (429). Retrying in {wait_time} seconds... (Attempt {attempt + 1}/{max_retries})")
                    time.sleep(wait_time)
                    continue
                else:
                    return f"API Error: Rate limit exceeded. Please try again later."
            
            else:
                return f"API Error: {response.status_code} - {response.text}"
        
        except requests.exceptions.Timeout:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(f"Request timeout. Retrying in {wait_time} seconds... (Attempt {attempt + 1}/{max_retries})")
                time.sleep(wait_time)
                continue
            else:
                return f"Error: Request timeout. The API took too long to respond."
        
        except Exception as e:
            return f"Error calling Gemini API: {str(e)}"
    
    return "Error: Failed to get response from API after multiple retries."

def generate_resume_summary(resume_text):
    """Generate resume summary using AI"""
    prompt = f"""You are an experienced technical recruiter.

Summarize the following resume in 5–6 bullet points.
Focus on:
- Core technical skills
- Experience level
- Key strengths
- Suitable job roles

Resume text:
{resume_text}

Provide only the bullet points, no additional text."""
    
    return call_gemini_api(prompt)

def extract_skills(resume_text):
    """Extract skills from resume using AI"""
    prompt = f"""Extract all technical skills from the resume below.

Group them under:
- Programming Languages
- Frameworks & Libraries
- Tools & Platforms
- Cloud / DevOps (if any)
- Other Relevant Skills

Return the output in clean bullet points only.

Resume text:
{resume_text}"""
    
    return call_gemini_api(prompt)

def match_job_role(resume_text, job_role="Python Developer Intern"):
    """Match resume against job role using AI"""
    prompt = f"""You are an HR analyst.

Compare the resume below with the following job role:
"{job_role}"

Evaluate the candidate on:
- Python proficiency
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

Format your response clearly with sections."""
    
    return call_gemini_api(prompt)

def analyze_skill_gaps(resume_text, job_role="Python Developer Intern"):
    """Analyze skill gaps using AI"""
    prompt = f"""You are a senior software engineer mentoring a Python intern.

Based on the resume below, list:
- Missing skills required for a {job_role}
- Recommended next learning steps (max 5)
- One project idea to improve employability

Resume text:
{resume_text}

Format your response clearly with sections."""
    
    return call_gemini_api(prompt)

def calculate_ats_score(resume_text, job_role="Python Developer Intern"):
    """Calculate ATS score using AI"""
    prompt = f"""Act as an Applicant Tracking System (ATS).

Score this resume for the role "{job_role}".

Output:
- ATS Score (0–100)
- Keyword match analysis
- Resume optimization suggestions (max 5)

Resume text:
{resume_text}

Format your response clearly with sections."""
    
    return call_gemini_api(prompt)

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
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        # Extract text from PDF
        resume_text = extract_text_from_pdf(filepath)
        
        if resume_text.startswith("Error"):
            return jsonify({'error': resume_text}), 500
        
        # Generate all analyses
        results = {
            'summary': generate_resume_summary(resume_text),
            'skills': extract_skills(resume_text),
            'job_match': match_job_role(resume_text, job_role),
            'skill_gaps': analyze_skill_gaps(resume_text, job_role),
            'ats_score': calculate_ats_score(resume_text, job_role),
            'job_role': job_role
        }
        
        # Clean up uploaded file
        os.remove(filepath)
        
        return jsonify(results), 200
    
    except Exception as e:
        return jsonify({'error': f'Server error: {str(e)}'}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
