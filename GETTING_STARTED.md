# 🎯 Getting Started - AI Resume Analyzer

Welcome! This guide will get you up and running in minutes.

---

## ⚡ 5-Minute Quick Start

### Step 1: Get Your API Key (2 minutes)

1. Open https://ai.google.dev/ in your browser
2. Click the **"Get API Key"** button
3. Click **"Create API key in new project"**
4. **Copy** your API key (it looks like: `AIzaSyD...`)
5. Keep it safe - you'll need it in Step 3

### Step 2: Run the Setup Script (2 minutes)

**Windows:**
```bash
run.bat
```

**macOS/Linux:**
```bash
chmod +x run.sh
./run.sh
```

The script will:
- ✅ Check Python installation
- ✅ Create virtual environment
- ✅ Install dependencies
- ✅ Check for `.env` file

### Step 3: Configure API Key (1 minute)

1. Open the `.env` file in a text editor
2. Find this line: `GEMINI_API_KEY=your_gemini_api_key_here`
3. Replace `your_gemini_api_key_here` with your actual API key
4. Save the file
5. The script will automatically start the application

### Step 4: Open in Browser

Your browser should automatically open to:
```
http://localhost:5000
```

If not, manually open that URL.

### Step 5: Upload & Analyze

1. Click **"Select PDF Resume"** or drag-drop a PDF
2. (Optional) Change the job role
3. Click **"Analyze Resume"**
4. Wait 10-30 seconds for analysis
5. Review the 5 analysis sections

**Done! 🎉**

---

## 📋 What You Get

After uploading a resume, you'll see:

### 1. 📝 Resume Summary
5-6 bullet points highlighting:
- Core technical skills
- Experience level
- Key strengths
- Suitable job roles

### 2. 💼 Extracted Skills
Skills organized by:
- Programming Languages
- Frameworks & Libraries
- Tools & Platforms
- Cloud / DevOps
- Other Relevant Skills

### 3. 🎯 Job Role Match
- Match percentage (0-100)
- 3 key strengths
- 3 improvement areas
- Hiring recommendation

### 4. 📚 Skill Gap Analysis
- Missing skills for the role
- Recommended learning steps
- Project ideas to improve

### 5. 🔍 ATS Score
- Applicant Tracking System score
- Keyword match analysis
- Resume optimization tips

---

## 🧪 Test It Out

### Using Sample Resume

We've included a sample resume for testing:

1. Open `SAMPLE_RESUME.txt`
2. Copy all the text
3. Paste into a Word document
4. Save as `test_resume.pdf`
5. Upload to the analyzer

Or convert the text file to PDF using:
- Online tools: https://smallpdf.com/txt-to-pdf
- Your OS: Print to PDF
- Python: `pip install reportlab`

### Try Different Job Roles

Test with different roles to see how analysis changes:
- "Python Developer"
- "Data Scientist"
- "Full Stack Developer"
- "DevOps Engineer"
- "Machine Learning Engineer"

---

## 🔧 Troubleshooting

### Problem: "API Error: 401"
**Solution:**
1. Check your API key in `.env` file
2. Make sure it's copied correctly (no extra spaces)
3. Verify the key is valid at https://ai.google.dev/
4. Restart the application

### Problem: "Port 5000 already in use"
**Solution:**
1. Close other applications using port 5000
2. Or edit `app.py` last line:
   ```python
   app.run(debug=True, port=5001)  # Use 5001 instead
   ```
3. Then visit `http://localhost:5001`

### Problem: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
1. Make sure virtual environment is activated
2. Run: `pip install -r requirements.txt`
3. Restart the application

### Problem: "Only PDF files are allowed"
**Solution:**
1. Make sure you're uploading a `.pdf` file
2. Not `.doc`, `.docx`, or `.txt`
3. Convert your file to PDF first

### Problem: "File size exceeds 16MB limit"
**Solution:**
1. Your resume PDF is too large
2. Try compressing the PDF
3. Or use a different resume file

### Problem: Application won't start
**Solution:**
1. Check Python is installed: `python --version`
2. Check virtual environment is activated
3. Check all dependencies: `pip list`
4. Check `.env` file exists
5. Check for error messages in console

---

## 📚 Next Steps

### Learn More
- Read `README.md` for full feature overview
- Read `SETUP_GUIDE.md` for detailed installation
- Read `QUICK_REFERENCE.md` for quick commands

### Customize
- Edit `config.py` to change prompts
- Edit `static/style.css` to change colors
- Edit `static/script.js` to change behavior

### Deploy
- Read `README.md` (Deployment section)
- Read `DEPLOYMENT_CHECKLIST.md`
- Deploy to Heroku, AWS, or other cloud

### Integrate
- Read `API_DOCUMENTATION.md`
- Use the API in your own applications
- Build on top of this project

---

## 🎓 Understanding the Project

### How It Works

```
1. You upload a PDF resume
   ↓
2. Application extracts text from PDF
   ↓
3. Text is sent to Google Gemini AI
   ↓
4. AI analyzes resume with 5 different prompts
   ↓
5. Results are formatted and displayed
   ↓
6. PDF is deleted (privacy)
```

### Technology Stack

- **Backend:** Python + Flask (web framework)
- **PDF:** PyPDF2 (text extraction)
- **AI:** Google Gemini API (analysis)
- **Frontend:** HTML + CSS + JavaScript
- **Environment:** python-dotenv (configuration)

### File Structure

```
app.py              - Main application logic
config.py           - Configuration & AI prompts
requirements.txt    - Python dependencies
.env                - API key (create from .env.example)

templates/
  index.html        - Web interface

static/
  style.css         - Styling
  script.js         - Frontend logic
```

---

## 💡 Tips & Tricks

### Tip 1: Use Clear Resumes
- Well-formatted resumes work better
- Include clear section headers
- Use standard resume format

### Tip 2: Include Keywords
- Add relevant technology names
- Include job titles you've held
- Mention certifications

### Tip 3: Customize Job Role
- Change job role for different analysis
- Get role-specific recommendations
- See how your resume matches different roles

### Tip 4: Review All Analyses
- Each analysis provides different insights
- Skills extraction is great for LinkedIn
- Job match shows your fit
- Skill gaps show what to learn
- ATS score shows optimization needs

### Tip 5: Use for Career Planning
- Identify skill gaps
- Plan learning path
- Improve resume
- Prepare for interviews

---

## ❓ FAQ

**Q: Is my resume data stored?**
A: No! Your resume is deleted immediately after analysis. No data is stored on our servers.

**Q: Does this cost money?**
A: The Gemini API has a free tier. You can analyze many resumes for free.

**Q: Can I use this for multiple resumes?**
A: Yes! Upload as many resumes as you want. Each is analyzed independently.

**Q: Can I change the job role?**
A: Yes! Enter any job title and get customized analysis.

**Q: What if the analysis is wrong?**
A: AI isn't perfect. Use the results as guidance, not absolute truth.

**Q: Can I deploy this online?**
A: Yes! See `README.md` for deployment options (Heroku, AWS, etc.).

**Q: Can I modify the prompts?**
A: Yes! Edit `config.py` to customize the AI prompts.

**Q: What file formats are supported?**
A: Currently only PDF. DOCX support coming soon.

**Q: How long does analysis take?**
A: Usually 10-30 seconds depending on resume length and API response time.

**Q: Can I use this offline?**
A: No, you need internet for the Gemini API. But you can modify it to use local AI models.

---

## 🚀 Advanced Usage

### Use as API

```python
import requests

with open('resume.pdf', 'rb') as f:
    files = {'file': f}
    data = {'job_role': 'Python Developer'}
    response = requests.post('http://localhost:5000/upload', 
                            files=files, data=data)
    results = response.json()
    print(results['summary'])
```

### Integrate with Other Tools

- Use the API in your own applications
- Build a resume screening tool
- Create a career planning app
- Integrate with job boards

### Customize Prompts

Edit `config.py` to change how AI analyzes resumes:

```python
PROMPTS['summary'] = """Your custom prompt here..."""
```

### Change UI Colors

Edit `static/style.css`:

```css
:root {
    --primary-color: #your-color;
    --secondary-color: #your-color;
}
```

---

## 📞 Getting Help

### Documentation
- `README.md` - Full documentation
- `SETUP_GUIDE.md` - Installation help
- `API_DOCUMENTATION.md` - API reference
- `DEVELOPMENT.md` - Development guide
- `QUICK_REFERENCE.md` - Quick commands

### Troubleshooting
- Check error messages carefully
- Review Flask console output
- Check browser console (F12)
- Verify API key and internet
- Try with different resume

### Common Issues
- See `SETUP_GUIDE.md` troubleshooting section
- See `README.md` FAQ section
- Check error messages in console

---

## ✅ Checklist

Before you start, make sure you have:

- [ ] Python 3.8+ installed
- [ ] Internet connection
- [ ] Gemini API key obtained
- [ ] Text editor (for `.env` file)
- [ ] PDF resume (for testing)
- [ ] Modern web browser

---

## 🎉 You're Ready!

You now have everything you need to:
- ✅ Upload resumes
- ✅ Get AI analysis
- ✅ Extract skills
- ✅ Match job roles
- ✅ Identify skill gaps
- ✅ Optimize for ATS

**Start analyzing resumes now!**

---

## 📖 Documentation Map

| Document | Purpose |
|----------|---------|
| `QUICK_REFERENCE.md` | Quick commands |
| `README.md` | Full documentation |
| `SETUP_GUIDE.md` | Installation help |
| `DEVELOPMENT.md` | Development guide |
| `API_DOCUMENTATION.md` | API reference |
| `DEPLOYMENT_CHECKLIST.md` | Deployment guide |
| `INDEX.md` | Navigation guide |

---

## 🔗 Useful Links

- [Google Gemini API](https://ai.google.dev/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Python Documentation](https://docs.python.org/3/)
- [PyPDF2 Guide](https://pypdf2.readthedocs.io/)

---

**Happy analyzing! 🚀**

*Questions? Check the documentation or review error messages.*

---

**Version:** 1.0.0 | **Status:** ✅ Ready to Use
