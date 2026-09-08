import joblib, pandas as pd, streamlit as st
from sklearn.metrics.pairwise import cosine_similarity
from src.resume_parser import extract_text_from_pdf, extract_text_from_docx
from src.skill_extractor import extract_skills, load_skills
from src.text_preprocessing import clean_text

st.set_page_config(page_title="AI Resume Analyzer",page_icon="📄",layout="wide")
st.title("📄 AI-Based Resume Analyzer")
st.write("NLP-powered Resume Analysis & Job Role Recommendation System")

@st.cache_resource
def load_model(): return joblib.load("model/job_role_model.pkl")
m=load_model(); skills=load_skills()
f=st.file_uploader("Upload Resume",type=["pdf","docx"])

if f:
    try:
        text=extract_text_from_pdf(f.getvalue()) if f.name.lower().endswith(".pdf") else extract_text_from_docx(f.getvalue())
    except Exception as e:
        st.error(f"Could not read file: {e}"); st.stop()
    if not text.strip(): st.error("No readable text found."); st.stop()
    v=m["vectorizer"].transform([clean_text(text)])
    scores=cosine_similarity(v,m["matrix"])[0]*100
    result=pd.DataFrame({"Job Role":m["roles"],"Match Score":scores}).sort_values("Match Score",ascending=False)
    found=extract_skills(text,skills)
    a,b,c=st.columns(3)
    a.metric("Skills Found",len(found)); b.metric("Top Role",result.iloc[0]["Job Role"]); c.metric("Top Match",f"{result.iloc[0]['Match Score']:.1f}%")
    st.subheader("🎯 Recommended Job Roles")
    st.dataframe(result.assign(**{"Match Score":result["Match Score"].map(lambda x:f"{x:.1f}%")}),hide_index=True,use_container_width=True)
    st.bar_chart(result.set_index("Job Role")["Match Score"])
    st.subheader("🛠️ Skills Detected")
    st.write(" • ".join(found) if found else "No skills detected.")
    with st.expander("View Extracted Resume Text"): st.text(text[:12000])
else:
    st.info("Upload a PDF or DOCX resume to start analysis.")
