import os, joblib, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from src.text_preprocessing import clean_text

df=pd.read_csv("dataset/job_roles.csv")
df["text"]=df["required_skills"].apply(clean_text)
vectorizer=TfidfVectorizer(ngram_range=(1,2),sublinear_tf=True)
matrix=vectorizer.fit_transform(df["text"])
os.makedirs("model",exist_ok=True)
joblib.dump({"vectorizer":vectorizer,"matrix":matrix,"roles":df["job_role"].tolist()},"model/job_role_model.pkl")
print("Trained model saved.")
