# 🛠 Development Guide

## Project Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Web Browser (Frontend)                    │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  HTML (index.html) + CSS (style.css) + JS (script.js)│   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓ HTTP
┌───────────────────────────────���─────────────────────────────┐
│                  Flask Backend (app.py)                      │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Routes: / (GET), /upload (POST)                     │   │
│  │  PDF Extraction: PyPDF2                              │   │
│  │  AI Analysis: Gemini API calls                       │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↓ HTTPS
┌─────────────────────────────────────────────────────────────┐
│              Google Gemini API (Cloud)                       │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  AI Model: Gemini 1.5 Flash                          │   │
│  │  Processes: 5 different analysis prompts             │   │
│  └──────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────┘
```

## Code Structure

### Backend (app.py)

**Key Functions:**

1. **`extract_text_from_pdf(pdf_path)`**
   - Uses PyPDF2 to read PDF file
   - Extracts text from all pages
   - Returns concatenated text

2. **`call_gemini_api(prompt)`**
   - Makes HTTP POST request to Gemini API
   - Sends prompt and receives AI response
   - Handles errors and timeouts

3. **`generate_resume_summary(resume_text)`**
   - Calls AI with summary prompt
   - Returns 5-6 bullet points

4. **`extract_skills(resume_text)`**
   - Calls AI with skills extraction prompt
   - Returns organized skill categories

5. **`match_job_role(resume_text, job_role)`**
   - Calls AI with job matching prompt
   - Returns match percentage and analysis

6. **`analyze_skill_gaps(resume_text, job_role)`**
   - Calls AI with skill gap prompt
   - Returns missing skills and learning path

7. **`calculate_ats_score(resume_text, job_role)`**
   - Calls AI with ATS scoring prompt
   - Returns score and optimization tips

**Routes:**

- `GET /` - Serves index.html
- `POST /upload` - Handles file upload and analysis

### Frontend (HTML/CSS/JS)

**index.html:**
- Upload form with file input
- Job role input field
- Loading spinner
- Results display sections
- Error handling UI

**style.css:**
- Responsive design (mobile-first)
- Gradient backgrounds
- Card-based layout
- Smooth animations
- Dark/light theme support

**script.js:**
- Form submission handling
- File upload via FormData
- API communication
- Result formatting and display
- Error handling

## Customization Guide

### 1. Modify AI Prompts

Edit prompts in `config.py` under `PROMPTS` dictionary:

```python
PROMPTS = {
    'summary': """Your custom prompt here...""",
    'skills': """Your custom prompt here...""",
    # ... etc
}
```

Or directly in `app.py` functions like `generate_resume_summary()`.

### 2. Change Default Job Role

In `config.py`:
```python
DEFAULT_JOB_ROLE = "Your Job Role Here"
```

### 3. Customize UI Colors

In `static/style.css`, modify CSS variables:
```css
:root {
    --primary-color: #6366f1;
    --secondary-color: #8b5cf6;
    --success-color: #10b981;
    /* ... etc */
}
```

### 4. Add New Analysis Type

1. Create new function in `app.py`:
```python
def new_analysis(resume_text, job_role):
    prompt = f"""Your prompt here..."""
    return call_gemini_api(prompt)
```

2. Add to `/upload` route:
```python
results = {
    # ... existing analyses
    'new_analysis': new_analysis(resume_text, job_role),
}
```

3. Add to HTML in `templates/index.html`:
```html
<div class="result-card">
    <div class="card-header">
        <h3>📊 New Analysis</h3>
    </div>
    <div class="card-content" id="newAnalysisContent"></div>
</div>
```

4. Add to JavaScript in `static/script.js`:
```javascript
document.getElementById('newAnalysisContent').innerHTML = 
    formatContent(data.new_analysis);
```

### 5. Add Support for More File Types

In `app.py`:
```python
ALLOWED_EXTENSIONS = {'pdf', 'docx', 'txt'}

def extract_text_from_file(file_path):
    if file_path.endswith('.pdf'):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith('.docx'):
        return extract_text_from_docx(file_path)
    # ... etc
```

## Testing

### Manual Testing

1. **Test with sample resume:**
   - Use SAMPLE_RESUME.txt as reference
   - Convert to PDF for testing

2. **Test different job roles:**
   - Python Developer
   - Data Scientist
   - Full Stack Developer
   - DevOps Engineer

3. **Test error handling:**
   - Upload non-PDF file
   - Upload corrupted PDF
   - Test with no API key
   - Test with invalid API key

### Automated Testing (Optional)

Create `test_app.py`:
```python
import unittest
from app import app

class TestApp(unittest.TestCase):
    def setUp(self):
        self.app = app.test_client()
    
    def test_index_page(self):
        response = self.app.get('/')
        self.assertEqual(response.status_code, 200)
    
    def test_upload_no_file(self):
        response = self.app.post('/upload')
        self.assertEqual(response.status_code, 400)

if __name__ == '__main__':
    unittest.main()
```

Run tests:
```bash
python -m pytest test_app.py
```

## Performance Optimization

### 1. Caching Results
```python
from functools import lru_cache

@lru_cache(maxsize=128)
def call_gemini_api(prompt):
    # ... API call
```

### 2. Async Processing
```python
from concurrent.futures import ThreadPoolExecutor

executor = ThreadPoolExecutor(max_workers=3)

# Run analyses in parallel
futures = [
    executor.submit(generate_resume_summary, resume_text),
    executor.submit(extract_skills, resume_text),
    # ... etc
]

results = [f.result() for f in futures]
```

### 3. Database Caching
```python
# Store results in database to avoid re-processing
# Useful for batch analysis
```

## Debugging

### Enable Debug Mode
```python
app.run(debug=True)
```

### Add Logging
```python
import logging

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

logger.debug(f"Processing resume: {filename}")
logger.error(f"API Error: {error}")
```

### Browser DevTools
- F12 to open DevTools
- Check Network tab for API calls
- Check Console for JavaScript errors

## Deployment Checklist

- [ ] Remove debug mode: `debug=False`
- [ ] Set strong SECRET_KEY
- [ ] Use environment variables for all secrets
- [ ] Enable HTTPS
- [ ] Set up proper logging
- [ ] Configure CORS if needed
- [ ] Add rate limiting
- [ ] Set up monitoring/alerts
- [ ] Test with production API key
- [ ] Backup database (if using)

## Common Issues & Solutions

### Issue: Slow API Response
**Solution:**
- Use async/parallel processing
- Implement caching
- Optimize prompts for shorter responses

### Issue: High API Costs
**Solution:**
- Use Gemini 1.5 Flash (cheaper)
- Implement result caching
- Batch process resumes

### Issue: PDF Extraction Errors
**Solution:**
- Validate PDF before processing
- Handle image-based PDFs
- Add OCR support (Tesseract)

### Issue: CORS Errors
**Solution:**
```python
from flask_cors import CORS
CORS(app)
```

## Future Enhancements

### Short Term
- [ ] Add DOCX support
- [ ] Implement result caching
- [ ] Add batch processing
- [ ] Create admin dashboard

### Medium Term
- [ ] Database integration (PostgreSQL)
- [ ] User authentication
- [ ] Resume storage
- [ ] Email notifications

### Long Term
- [ ] Mobile app
- [ ] Browser extension
- [ ] API for third-party integration
- [ ] Advanced analytics

## Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Google Gemini API](https://ai.google.dev/docs)
- [PyPDF2 Guide](https://pypdf2.readthedocs.io/)
- [Python Best Practices](https://pep8.org/)
- [REST API Design](https://restfulapi.net/)

## Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/new-feature`
3. Make changes and test
4. Commit: `git commit -am 'Add new feature'`
5. Push: `git push origin feature/new-feature`
6. Create Pull Request

## Code Style

- Follow PEP 8 for Python
- Use meaningful variable names
- Add docstrings to functions
- Comment complex logic
- Keep functions small and focused

---

**Happy coding! 🚀**
