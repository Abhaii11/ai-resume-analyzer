<<<<<<< HEAD
# ai-resume-analyzer
=======
# 🤖 AI Resume Analyzer

An intelligent resume analysis tool powered by Google's Gemini AI. Upload your resume in PDF format and get comprehensive AI-driven insights including skills extraction, job matching, and ATS scoring.

## 🎯 Problem

Recruiters and job seekers face challenges:
- **Manual resume review** is time-consuming
- **Skill extraction** requires careful reading
- **Job matching** is subjective and inconsistent
- **ATS optimization** is unclear to candidates
- **Skill gap analysis** helps with career planning

## ✅ Solution

This AI Resume Analyzer automates the entire process:
- **Instant PDF parsing** - Extract text from resumes automatically
- **AI-powered analysis** - Get 5 different perspectives on your resume
- **Structured insights** - Skills, summary, job match, gaps, and ATS score
- **Job role customization** - Analyze against any job title
- **User-friendly interface** - Simple upload and instant results

## �� Tech Stack

- **Backend**: Python + Flask
- **PDF Processing**: PyPDF2
- **AI Engine**: Google Gemini API (Free tier available)
- **Frontend**: HTML5 + CSS3 + Vanilla JavaScript
- **HTTP Client**: Requests library

## 📋 Features

### 1. **Resume Summary** 📝
- 5-6 bullet points highlighting key information
- Focus on technical skills, experience level, and strengths
- Identifies suitable job roles

### 2. **Skills Extraction** 💼
- Organized skill categories:
  - Programming Languages
  - Frameworks & Libraries
  - Tools & Platforms
  - Cloud / DevOps
  - Other Relevant Skills

### 3. **Job Role Matching** 🎯
- Match percentage (0-100)
- 3 key strengths
- 3 improvement areas
- Hiring recommendation (Yes/Maybe/No)

### 4. **Skill Gap Analysis** 📚
- Missing skills for target role
- Recommended learning steps (max 5)
- Project ideas to improve employability

### 5. **ATS Score** 🔍
- Applicant Tracking System score (0-100)
- Keyword match analysis
- Resume optimization suggestions

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip (Python package manager)
- Google Gemini API key (free)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git
cd ai-resume-analyzer
```

2. **Create virtual environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Get Gemini API Key**
   - Visit: https://ai.google.dev/
   - Click "Get API Key"
   - Create a new API key (free tier available)

5. **Configure environment**
```bash
# Copy example file
cp .env.example .env

# Edit .env and add your API key
# GEMINI_API_KEY=your_api_key_here
```

6. **Run the application**
```bash
python app.py
```

7. **Open in browser**
```
http://localhost:5000
```

## 📁 Project Structure

```
ai-resume-analyzer/
├── app.py                 # Flask application & API routes
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # This file
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── style.css         # Styling
│   └── script.js         # Frontend logic
└── uploads/              # Temporary resume storage (auto-created)
```

## 🔑 API Endpoints

### POST `/upload`
Upload and analyze a resume

**Request:**
- `file` (multipart/form-data): PDF resume file
- `job_role` (form-data): Target job role (optional, default: "Python Developer Intern")

**Response:**
```json
{
  "summary": "Resume summary text...",
  "skills": "Extracted skills...",
  "job_match": "Job matching analysis...",
  "skill_gaps": "Skill gap analysis...",
  "ats_score": "ATS score and optimization...",
  "job_role": "Python Developer Intern"
}
```

## 💡 Usage Examples

### Example 1: Analyze for Python Developer Role
1. Upload your resume (PDF)
2. Keep default job role or enter "Python Developer"
3. Click "Analyze Resume"
4. Review all 5 analysis sections

### Example 2: Analyze for Different Role
1. Upload your resume
2. Change job role to "Data Scientist" or "Full Stack Developer"
3. Get customized analysis for that role

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Real-time Loading**: Visual feedback during analysis
- **Clean Layout**: Easy-to-read result cards
- **Color-coded Sections**: Different colors for different analysis types
- **Smooth Animations**: Professional transitions and effects

## 🔒 Security & Privacy

- Uploaded files are **deleted immediately** after processing
- No data is stored on the server
- API calls go directly to Google Gemini
- No personal information is logged

## 📊 Sample Output

### Resume Summary
```
• 5+ years of Python development experience
• Strong background in web frameworks (Django, Flask)
• Proficient in database design and optimization
• Suitable for Senior Python Developer or Tech Lead roles
• Demonstrated leadership in cross-functional teams
```

### Skills Extraction
```
Programming Languages:
• Python
• JavaScript
• SQL

Frameworks & Libraries:
• Django
• Flask
• React
```

### Job Match (Python Developer Intern)
```
Match Percentage: 85%

Strengths:
1. Strong Python fundamentals
2. Project experience with real-world applications
3. Problem-solving demonstrated through projects

Improvement Areas:
1. Limited professional experience
2. Need more DevOps knowledge
3. Soft skills documentation

Recommendation: Yes
```

## 🐛 Troubleshooting

### Issue: "API Error: 401"
- **Solution**: Check your Gemini API key in `.env` file
- Ensure the key is valid and has API access enabled

### Issue: "Only PDF files are allowed"
- **Solution**: Make sure you're uploading a `.pdf` file, not `.doc` or `.docx`

### Issue: "Max file size exceeded"
- **Solution**: Resume file is larger than 16MB. Try a smaller file.

### Issue: "Error extracting PDF"
- **Solution**: PDF might be corrupted or image-based. Try a text-based PDF.

## 🚀 Deployment

### Deploy to Heroku
```bash
# Install Heroku CLI
# Login to Heroku
heroku login

# Create app
heroku create your-app-name

# Set environment variable
heroku config:set GEMINI_API_KEY=your_key

# Deploy
git push heroku main
```

### Deploy to PythonAnywhere
1. Upload project files
2. Create virtual environment
3. Set up web app configuration
4. Add environment variables in web app settings

## 📈 Future Enhancements

- [ ] Support for DOCX files
- [ ] Batch resume analysis
- [ ] Resume comparison tool
- [ ] Interview preparation tips
- [ ] Salary insights based on skills
- [ ] LinkedIn profile integration
- [ ] Resume templates and suggestions
- [ ] Multi-language support

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- Google Gemini API for AI capabilities
- PyPDF2 for PDF processing
- Flask for web framework
- Community feedback and suggestions

## 📧 Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Email: support@example.com
- Check existing issues first

## 🎓 Learning Resources

- [Google Gemini API Docs](https://ai.google.dev/docs)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PyPDF2 Guide](https://pypdf2.readthedocs.io/)
- [REST API Best Practices](https://restfulapi.net/)

---

**Made with ❤️ for job seekers and recruiters**
>>>>>>> master
