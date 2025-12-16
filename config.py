"""
Configuration file for AI Resume Analyzer
Customize prompts, settings, and API parameters here
"""

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
GEMINI_API_URL = "https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent"

# Flask Configuration
FLASK_ENV = os.getenv('FLASK_ENV', 'development')
FLASK_DEBUG = os.getenv('FLASK_DEBUG', True)
SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# File Upload Configuration
MAX_FILE_SIZE = 16 * 1024 * 1024  # 16MB
ALLOWED_EXTENSIONS = {'pdf'}
UPLOAD_FOLDER = 'uploads'

# AI Prompts Configuration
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

# Default Job Role
DEFAULT_JOB_ROLE = "Python Developer Intern"

# Application Settings
APP_NAME = "AI Resume Analyzer"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "AI-powered resume analysis tool using Google Gemini"

# Logging Configuration
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_FILE = 'app.log'

# Server Configuration
HOST = '127.0.0.1'
PORT = int(os.getenv('PORT', 5000))
DEBUG = FLASK_DEBUG

# Timeout Configuration (in seconds)
API_TIMEOUT = 60
UPLOAD_TIMEOUT = 30

# Rate Limiting (optional)
RATE_LIMIT_ENABLED = False
RATE_LIMIT_REQUESTS = 10
RATE_LIMIT_PERIOD = 3600  # 1 hour

# Feature Flags
FEATURES = {
    'resume_summary': True,
    'skill_extraction': True,
    'job_matching': True,
    'skill_gap_analysis': True,
    'ats_scoring': True,
    'batch_analysis': False,  # Coming soon
    'resume_comparison': False,  # Coming soon
}

# UI Configuration
UI_CONFIG = {
    'theme': 'light',  # 'light' or 'dark'
    'show_loading_spinner': True,
    'animation_enabled': True,
    'results_per_page': 5,
}

# Error Messages
ERROR_MESSAGES = {
    'no_file': 'No file provided',
    'invalid_file': 'Only PDF files are allowed',
    'file_too_large': 'File size exceeds 16MB limit',
    'extraction_failed': 'Failed to extract text from PDF',
    'api_error': 'AI API error occurred',
    'invalid_api_key': 'Invalid or missing API key',
    'network_error': 'Network error occurred',
}

# Success Messages
SUCCESS_MESSAGES = {
    'upload_success': 'Resume uploaded successfully',
    'analysis_complete': 'Analysis completed successfully',
}
