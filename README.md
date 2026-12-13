# AI-Resume-Analyzer
# 🤖 AI-Based Resume Analyzer and Job Role Recommendation System

An AI-powered Resume Analyzer that uses **Natural Language Processing (NLP)** and **Machine Learning** to analyze resumes, extract skills, and recommend suitable job roles.

## 📌 Project Overview

This project helps students and job seekers understand how well their resume matches different job roles.

The system:

* 📄 Accepts resumes in **PDF/DOCX** format
* 🔍 Extracts text from the resume
* 🧠 Identifies technical skills using NLP
* 📊 Calculates job-role matching scores
* 💼 Recommends suitable job roles
* 📈 Displays results using charts
* 💡 Shows skills that can be improved

## 🎯 Objectives

1. Automate resume analysis using NLP.
2. Extract important skills from resumes.
3. Match resumes with suitable job roles.
4. Provide job recommendations based on skills.
5. Help users identify missing or recommended skills.

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **Natural Language Processing (NLP)**
* **Scikit-learn**
* **TF-IDF**
* **Cosine Similarity**
* **Pandas**
* **NumPy**
* **PyPDF2**
* **python-docx**
* **Matplotlib**

## ⚙️ System Workflow

```text
Resume Upload
      ↓
Resume Text Extraction
      ↓
Text Preprocessing
      ↓
Skill Extraction
      ↓
TF-IDF Feature Extraction
      ↓
Job Role Matching
      ↓
Cosine Similarity
      ↓
Job Role Recommendation
      ↓
Result + Match Score
```

## 💼 Supported Job Roles

The system can recommend roles such as:

* Data Analyst
* Python Developer
* Machine Learning Engineer
* NLP Engineer
* Web Developer
* Data Scientist

## 📂 Project Structure

```text
AI-Resume-Analyzer/
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
├── LICENSE
│
├── dataset/
│   ├── job_roles.csv
│   └── skills.csv
│
├── model/
│   └── job_role_model.pkl
│
├── src/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   └── text_preprocessing.py
│
├── sample_resumes/
│   ├── sample_resume_1.pdf
│   └── sample_resume_2.pdf
│
├── screenshots/
│   └── 00_real_project_screenshots.png
│
└── report/
    └── AI_Resume_Analyzer_Report.pdf
```

## 🚀 How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/AI-Resume-Analyzer.git
```

### 2. Open the Project Folder

```bash
cd AI-Resume-Analyzer
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## 📸 Project Screenshots

![AI Resume Analyzer Screenshots](screenshots/00_real_project_screenshots.png)

## 🧪 Sample Resume

Two sample resumes are included in the `sample_resumes` folder for testing the application.

You can upload a sample resume and check the extracted skills and recommended job roles.

## 📊 Machine Learning Method

The project uses **TF-IDF (Term Frequency–Inverse Document Frequency)** to convert resume/job-role text into numerical features.

**Cosine Similarity** is then used to calculate how closely the resume matches each job role.

Higher similarity means a better job-role match.

## 🔮 Future Scope

* Add more job roles.
* Use advanced transformer-based NLP models.
* Add LinkedIn/job portal integration.
* Improve resume scoring.
* Add interview question recommendations.
* Add multilingual resume analysis.
* Deploy the application online.

## 👨‍💻 Author

**Sneha Kalsarpe**

Engineering Student

## 📜 License

This project is created for **educational and academic purposes**.
