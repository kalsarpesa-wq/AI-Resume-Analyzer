# 📄 AI-Based Resume Analyzer and Job Role Recommendation System using NLP

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![NLP](https://img.shields.io/badge/NLP-TF--IDF-green)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-red)

An NLP-based application that analyzes a resume, extracts skills, and recommends suitable job roles using **TF-IDF and Cosine Similarity**.

## ✨ Features
- PDF/DOCX resume upload
- Resume text extraction
- NLP preprocessing
- Skill extraction
- Job role recommendation
- Match percentage
- Interactive dashboard
- CSV-ready job-role dataset
- Downloadable project report

## 🧠 Workflow
```text
Resume Upload → Text Extraction → NLP Preprocessing → Skill Extraction
→ TF-IDF → Cosine Similarity → Job Role Ranking → Dashboard
```

## 🖼️ Screenshots

### Home Page
![Home](screenshots/01_home_page.png)

### Resume Upload
![Upload](screenshots/02_resume_upload.png)

### Analysis Result
![Result](screenshots/03_analysis_result.png)

### Job Recommendations
![Recommendations](screenshots/04_job_recommendation.png)

## 📁 Project Structure
```text
AI-Resume-Analyzer/
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── LICENSE
├── dataset/
│   ├── job_roles.csv
│   └── skills.csv
├── model/
│   └── job_role_model.pkl
├── src/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── text_preprocessing.py
├── sample_resumes/
│   ├── sample_resume_1.pdf
│   └── sample_resume_2.pdf
├── report/
│   └── AI_Resume_Analyzer_Report.pdf
└── screenshots/
    ├── 01_home_page.png
    ├── 02_resume_upload.png
    ├── 03_analysis_result.png
    └── 04_job_recommendation.png
```

## ▶️ Run Locally
```bash
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

## ⚠️ Note
This is an educational project. Recommendations are based on the included skill profiles and should not be treated as professional hiring decisions.

## 🔮 Future Scope
- BERT/Transformers
- Larger job-role dataset
- ATS score
- Resume vs Job Description matching
- Multilingual NLP
- Resume improvement suggestions

## 👨‍💻 Author
**Yash Dudhane**
