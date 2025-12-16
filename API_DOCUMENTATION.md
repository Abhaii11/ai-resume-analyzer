# 📚 API Documentation

## Overview

The AI Resume Analyzer provides a simple REST API for uploading and analyzing resumes. The API processes PDF files and returns AI-generated insights using Google's Gemini API.

## Base URL

```
http://localhost:5000
```

## Authentication

Currently, the API does not require authentication. However, you must have a valid Gemini API key configured in the `.env` file.

## Endpoints

### 1. GET `/`

Serves the web interface (HTML page).

**Request:**
```
GET / HTTP/1.1
Host: localhost:5000
```

**Response:**
- Status: `200 OK`
- Content-Type: `text/html`
- Body: HTML page with upload form and results display

**Example:**
```bash
curl http://localhost:5000/
```

---

### 2. POST `/upload`

Upload a resume PDF and get AI analysis.

**Request:**
```
POST /upload HTTP/1.1
Host: localhost:5000
Content-Type: multipart/form-data

file: <PDF file>
job_role: <string> (optional)
```

**Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `file` | File | Yes | PDF resume file (max 16MB) |
| `job_role` | String | No | Target job role (default: "Python Developer Intern") |

**Response:**

**Success (200 OK):**
```json
{
  "summary": "Resume summary text...",
  "skills": "Extracted skills text...",
  "job_match": "Job matching analysis...",
  "skill_gaps": "Skill gap analysis...",
  "ats_score": "ATS score and optimization...",
  "job_role": "Python Developer Intern"
}
```

**Error (400 Bad Request):**
```json
{
  "error": "Only PDF files are allowed"
}
```

**Error (500 Internal Server Error):**
```json
{
  "error": "Server error: <error details>"
}
```

**Status Codes:**
- `200 OK` - Analysis completed successfully
- `400 Bad Request` - Invalid file or missing parameters
- `500 Internal Server Error` - Server-side error

**Example:**

Using cURL:
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@resume.pdf" \
  -F "job_role=Python Developer"
```

Using Python:
```python
import requests

with open('resume.pdf', 'rb') as f:
    files = {'file': f}
    data = {'job_role': 'Python Developer'}
    response = requests.post('http://localhost:5000/upload', 
                            files=files, data=data)
    
print(response.json())
```

Using JavaScript:
```javascript
const formData = new FormData();
formData.append('file', fileInput.files[0]);
formData.append('job_role', 'Python Developer');

fetch('http://localhost:5000/upload', {
    method: 'POST',
    body: formData
})
.then(response => response.json())
.then(data => console.log(data));
```

---

## Response Format

### Resume Summary

**Field:** `summary`

**Description:** 5-6 bullet points summarizing the resume

**Example:**
```
• 5+ years of Python development experience
• Strong background in web frameworks (Django, Flask)
• Proficient in database design and optimization
• Suitable for Senior Python Developer or Tech Lead roles
• Demonstrated leadership in cross-functional teams
```

### Skills Extraction

**Field:** `skills`

**Description:** Skills organized by category

**Example:**
```
Programming Languages:
• Python
• JavaScript
• SQL

Frameworks & Libraries:
• Django
• Flask
• React

Tools & Platforms:
• Git
• Docker
• Linux
```

### Job Role Matching

**Field:** `job_match`

**Description:** Detailed job matching analysis

**Example:**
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

### Skill Gap Analysis

**Field:** `skill_gaps`

**Description:** Missing skills and learning recommendations

**Example:**
```
Missing Skills:
• Advanced Python (async/await, decorators)
• Docker and containerization
• CI/CD pipelines

Recommended Learning Steps:
1. Complete advanced Python course
2. Learn Docker basics
3. Study GitHub Actions
4. Build a project with CI/CD
5. Contribute to open source

Project Idea:
Build a microservices application with Docker and deploy using GitHub Actions
```

### ATS Score

**Field:** `ats_score`

**Description:** Applicant Tracking System score and optimization tips

**Example:**
```
ATS Score: 78/100

Keyword Match Analysis:
• Python: Found (5 times)
• Django: Found (3 times)
• REST API: Found (2 times)
• Docker: Not found
• Kubernetes: Not found

Optimization Suggestions:
1. Add more industry keywords
2. Include specific technologies used
3. Quantify achievements with metrics
4. Use standard resume format
5. Add relevant certifications
```

---

## Error Handling

### Common Errors

**1. No File Provided**
```json
{
  "error": "No file provided"
}
```
**Solution:** Include a file in the request

**2. Invalid File Type**
```json
{
  "error": "Only PDF files are allowed"
}
```
**Solution:** Upload a PDF file, not DOCX or other formats

**3. File Too Large**
```json
{
  "error": "File size exceeds 16MB limit"
}
```
**Solution:** Use a smaller PDF file

**4. PDF Extraction Failed**
```json
{
  "error": "Error extracting PDF: ..."
}
```
**Solution:** Ensure PDF is not corrupted or image-based

**5. API Error**
```json
{
  "error": "API Error: 401 - Invalid API key"
}
```
**Solution:** Check your Gemini API key in `.env` file

**6. Network Error**
```json
{
  "error": "Network error occurred"
}
```
**Solution:** Check internet connection and API availability

---

## Rate Limiting

Currently, there is no rate limiting implemented. However, the Gemini API has its own rate limits:
- Free tier: 60 requests per minute
- Paid tier: Higher limits based on plan

---

## Request/Response Examples

### Example 1: Basic Resume Analysis

**Request:**
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@john_resume.pdf"
```

**Response:**
```json
{
  "summary": "• 3+ years Python development\n• Django and Flask expertise\n• Full-stack capabilities\n• Suitable for Python Developer roles",
  "skills": "Programming Languages:\n• Python\n• JavaScript\n\nFrameworks:\n• Django\n• Flask",
  "job_match": "Match: 85%\nStrengths:\n1. Python proficiency\n2. Project experience\n3. Problem-solving",
  "skill_gaps": "Missing:\n• Advanced async Python\n• Docker\n\nLearning:\n1. Async/await patterns\n2. Docker basics",
  "ats_score": "Score: 78/100\nKeywords found: Python, Django, REST API",
  "job_role": "Python Developer Intern"
}
```

### Example 2: Custom Job Role

**Request:**
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@resume.pdf" \
  -F "job_role=Data Scientist"
```

**Response:**
```json
{
  "summary": "...",
  "skills": "...",
  "job_match": "Match: 65%\nStrengths:\n1. Python skills\n2. Data analysis experience\n3. Statistical knowledge",
  "skill_gaps": "Missing:\n• Machine Learning frameworks\n• SQL optimization\n• Big Data tools",
  "ats_score": "Score: 72/100",
  "job_role": "Data Scientist"
}
```

---

## Integration Examples

### Python Integration

```python
import requests
import json

def analyze_resume(pdf_path, job_role="Python Developer"):
    """Analyze a resume using the API"""
    
    with open(pdf_path, 'rb') as f:
        files = {'file': f}
        data = {'job_role': job_role}
        
        response = requests.post(
            'http://localhost:5000/upload',
            files=files,
            data=data
        )
    
    if response.status_code == 200:
        results = response.json()
        print(f"Job Role: {results['job_role']}")
        print(f"\nSummary:\n{results['summary']}")
        print(f"\nSkills:\n{results['skills']}")
        print(f"\nJob Match:\n{results['job_match']}")
        return results
    else:
        print(f"Error: {response.json()['error']}")
        return None

# Usage
results = analyze_resume('resume.pdf', 'Python Developer')
```

### JavaScript Integration

```javascript
async function analyzeResume(file, jobRole = 'Python Developer') {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('job_role', jobRole);
    
    try {
        const response = await fetch('http://localhost:5000/upload', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error);
        }
        
        const results = await response.json();
        console.log('Analysis Results:', results);
        return results;
    } catch (error) {
        console.error('Error:', error.message);
        return null;
    }
}

// Usage
const fileInput = document.getElementById('resumeFile');
analyzeResume(fileInput.files[0], 'Python Developer');
```

### cURL Examples

**Basic Analysis:**
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@resume.pdf"
```

**With Custom Job Role:**
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@resume.pdf" \
  -F "job_role=Data Scientist"
```

**Save Response to File:**
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@resume.pdf" \
  -o analysis_results.json
```

---

## Performance Considerations

- **Processing Time:** 10-30 seconds per resume (depends on resume length and API response time)
- **File Size:** Maximum 16MB
- **Concurrent Requests:** Limited by Gemini API rate limits
- **Timeout:** 60 seconds per request

---

## Best Practices

1. **Error Handling:** Always check response status codes
2. **Timeouts:** Implement timeouts for API calls
3. **Retry Logic:** Implement exponential backoff for failed requests
4. **Caching:** Cache results to avoid re-processing same resume
5. **Validation:** Validate file before uploading
6. **Security:** Never expose API keys in client-side code

---

## Troubleshooting

### API Returns 401 Error
- Check Gemini API key in `.env`
- Verify API key is valid
- Ensure API has Generative Language API enabled

### Slow Response Times
- Check internet connection
- Verify Gemini API status
- Try with shorter resume
- Check server logs for errors

### File Upload Fails
- Ensure file is valid PDF
- Check file size (max 16MB)
- Try different PDF file
- Check browser console for errors

---

## Future API Enhancements

- [ ] Batch resume analysis
- [ ] Resume comparison
- [ ] Webhook support
- [ ] API key authentication
- [ ] Rate limiting
- [ ] Result caching
- [ ] Database storage
- [ ] Advanced filtering

---

## Support

For API issues or questions:
1. Check this documentation
2. Review error messages carefully
3. Check Flask debug output
4. Verify API key and internet connection
5. Try with different resume file

---

**Last Updated:** 2024
**API Version:** 1.0
