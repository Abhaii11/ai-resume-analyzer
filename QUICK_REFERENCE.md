# ⚡ Quick Reference Card

## 🚀 Start in 5 Minutes

### Windows
```bash
run.bat
```

### macOS/Linux
```bash
chmod +x run.sh
./run.sh
```

---

## 🔑 Get API Key

1. Go to https://ai.google.dev/
2. Click "Get API Key"
3. Copy key
4. Paste in `.env` file

---

## 📋 File Locations

| File | Purpose |
|------|---------|
| `app.py` | Main application |
| `config.py` | Settings & prompts |
| `.env` | API key (create from `.env.example`) |
| `templates/index.html` | Web interface |
| `static/style.css` | Styling |
| `static/script.js` | Frontend logic |

---

## 🌐 Access Points

| URL | Purpose |
|-----|---------|
| `http://localhost:5000` | Web interface |
| `http://localhost:5000/upload` | API endpoint |

---

## 📤 Upload Resume

1. Click upload or drag-drop PDF
2. (Optional) Change job role
3. Click "Analyze Resume"
4. Wait 10-30 seconds
5. Review 5 analyses

---

## 🎯 5 Analysis Types

1. **Summary** - 5-6 bullet points
2. **Skills** - Organized by category
3. **Job Match** - Percentage + analysis
4. **Skill Gaps** - Missing skills + learning path
5. **ATS Score** - Optimization tips

---

## 🔧 Customize

### Change Job Role
Edit `config.py`:
```python
DEFAULT_JOB_ROLE = "Your Role"
```

### Change Prompts
Edit `config.py` `PROMPTS` dictionary

### Change Colors
Edit `static/style.css` CSS variables

---

## 🐛 Troubleshooting

| Problem | Solution |
|---------|----------|
| API Error 401 | Check `.env` API key |
| Port in use | Change port in `app.py` |
| Module not found | Activate virtual environment |
| PDF error | Use valid PDF file |

---

## 📚 Documentation

| File | Content |
|------|---------|
| `README.md` | Overview & features |
| `SETUP_GUIDE.md` | Installation steps |
| `DEVELOPMENT.md` | Architecture & customization |
| `API_DOCUMENTATION.md` | API reference |
| `PROJECT_SUMMARY.md` | Complete overview |

---

## 💻 Commands

```bash
# Activate virtual environment (Windows)
venv\Scripts\activate

# Activate virtual environment (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py

# Deactivate virtual environment
deactivate
```

---

## 🔗 Useful Links

- [Google Gemini API](https://ai.google.dev/)
- [Flask Docs](https://flask.palletsprojects.com/)
- [PyPDF2 Docs](https://pypdf2.readthedocs.io/)

---

## ✅ Checklist

- [ ] Python 3.8+ installed
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] API key obtained
- [ ] `.env` file configured
- [ ] Application running
- [ ] Browser opens to localhost:5000
- [ ] Upload test resume
- [ ] Review analysis results

---

## 🎓 Next Steps

1. **Test** with sample resume
2. **Customize** job roles and prompts
3. **Deploy** to cloud (Heroku, AWS, etc.)
4. **Integrate** with other tools
5. **Enhance** with new features

---

## 📞 Quick Help

**Can't start?**
→ Check SETUP_GUIDE.md

**How to use?**
→ Check README.md

**Want to customize?**
→ Check DEVELOPMENT.md

**Need API help?**
→ Check API_DOCUMENTATION.md

---

**Version:** 1.0.0 | **Status:** ✅ Ready to Use
