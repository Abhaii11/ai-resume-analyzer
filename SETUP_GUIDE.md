# 🚀 Complete Setup Guide

## Step-by-Step Installation

### Step 1: Get Gemini API Key (5 minutes)

1. Go to [Google AI Studio](https://ai.google.dev/)
2. Click **"Get API Key"** button
3. Click **"Create API key in new project"**
4. Copy your API key (keep it safe!)
5. You now have free access to Gemini API

### Step 2: Clone or Download Project

**Option A: Using Git**
```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git
cd ai-resume-analyzer
```

**Option B: Manual Download**
- Download the project as ZIP
- Extract to your desired location
- Open terminal/command prompt in the folder

### Step 3: Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` in your terminal prompt.

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- Flask (web framework)
- PyPDF2 (PDF processing)
- python-dotenv (environment variables)
- requests (HTTP client)

### Step 5: Configure API Key

1. Copy the example file:
```bash
cp .env.example .env
```

2. Open `.env` file in a text editor

3. Replace `your_gemini_api_key_here` with your actual API key:
```
GEMINI_API_KEY=AIzaSyD...your_actual_key...
```

4. Save the file

### Step 6: Run the Application

```bash
python app.py
```

You should see:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 7: Open in Browser

1. Open your web browser
2. Go to: `http://localhost:5000`
3. You should see the AI Resume Analyzer interface

## ✅ Verification Checklist

- [ ] Python 3.8+ installed (`python --version`)
- [ ] Virtual environment created and activated
- [ ] All dependencies installed (`pip list`)
- [ ] `.env` file created with API key
- [ ] Flask app running without errors
- [ ] Web interface loads in browser
- [ ] Upload button is visible

## 🧪 Test the Application

1. **Create a test resume** (or use an existing one)
2. **Upload the PDF** through the web interface
3. **Wait for analysis** (usually 10-30 seconds)
4. **Review results** - you should see all 5 analyses

## 🔧 Troubleshooting

### Problem: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
# Make sure virtual environment is activated
# Then reinstall dependencies
pip install -r requirements.txt
```

### Problem: "GEMINI_API_KEY not found"
**Solution:**
1. Check `.env` file exists in project root
2. Verify API key is correctly pasted
3. Restart Flask app after updating `.env`

### Problem: "Port 5000 already in use"
**Solution:**
```bash
# Use a different port
python app.py --port 5001
```

Or modify `app.py` last line:
```python
app.run(debug=True, port=5001)
```

### Problem: "PDF upload fails"
**Solution:**
1. Ensure file is a valid PDF (not corrupted)
2. Check file size is under 16MB
3. Try a different PDF file

### Problem: "API returns 401 error"
**Solution:**
1. Verify API key is correct
2. Check API key has Generative Language API enabled
3. Generate a new API key from Google AI Studio

## 📱 Using the Application

### Basic Workflow

1. **Upload Resume**
   - Click file input or drag-drop PDF
   - Optionally change job role
   - Click "Analyze Resume"

2. **Wait for Analysis**
   - Loading spinner appears
   - AI processes your resume (10-30 seconds)

3. **Review Results**
   - Resume Summary
   - Extracted Skills
   - Job Role Match
   - Skill Gap Analysis
   - ATS Score

4. **Analyze Another**
   - Click "Analyze Another Resume"
   - Upload new file

### Customizing Job Role

Instead of default "Python Developer Intern", try:
- "Data Scientist"
- "Full Stack Developer"
- "DevOps Engineer"
- "Product Manager"
- "Machine Learning Engineer"

## 🌐 Accessing from Other Devices

To access from another computer on your network:

1. Find your computer's IP address:
   - **Windows**: `ipconfig` (look for IPv4 Address)
   - **macOS/Linux**: `ifconfig` (look for inet)

2. On other device, visit:
   ```
   http://YOUR_IP:5000
   ```

## 📦 Project Structure Explained

```
ai-resume-analyzer/
├── app.py                 # Main Flask application
│   ├── PDF extraction logic
│   ├── Gemini API calls
│   └── Flask routes
│
├── templates/
│   └── index.html        # Web interface
│       ├── Upload form
│       ├── Loading spinner
│       └── Results display
│
├── static/
│   ├── style.css         # Styling (responsive design)
│   └── script.js         # Frontend interactions
│
├── requirements.txt      # Python dependencies
├── .env                  # API key (create from .env.example)
└── README.md            # Documentation
```

## 🔐 Security Notes

- **Never commit `.env` file** to GitHub
- **Keep API key private** - don't share it
- **Uploaded files are deleted** immediately after processing
- **No data is stored** on the server
- **Use HTTPS** when deploying to production

## 🚀 Next Steps

### Local Development
- Modify prompts in `app.py` for different analyses
- Customize CSS in `static/style.css`
- Add new features in `static/script.js`

### Deployment
- Deploy to Heroku (free tier available)
- Deploy to PythonAnywhere
- Deploy to AWS, Google Cloud, or Azure

### Enhancement Ideas
- Add support for DOCX files
- Batch resume analysis
- Resume comparison tool
- Interview preparation tips
- Salary insights

## 📚 Learning Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Google Gemini API](https://ai.google.dev/docs)
- [PyPDF2 Documentation](https://pypdf2.readthedocs.io/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)

## 💬 Getting Help

1. Check the README.md for common issues
2. Review error messages carefully
3. Check Flask debug output in terminal
4. Verify API key and internet connection
5. Try with a different PDF file

## ✨ Tips for Best Results

1. **Use clear, well-formatted resumes** - AI reads better structured text
2. **Include relevant keywords** - Helps with skill extraction
3. **Use standard resume sections** - Experience, Skills, Education
4. **Customize job role** - Get more relevant analysis
5. **Review all 5 analyses** - Each provides different insights

---

**You're all set! Happy analyzing! 🎉**
