import re, pandas as pd
from src.text_preprocessing import clean_text

def load_skills(path='dataset/skills.csv'):
    return pd.read_csv(path)['skill'].dropna().tolist()

def extract_skills(text, skill_list=None):
    found=[]; clean=clean_text(text)
    for skill in (skill_list or load_skills()):
        s=clean_text(skill)
        if re.search(r'(?<!\w)'+re.escape(s)+r'(?!\w)',clean): found.append(skill)
    return sorted(set(found),key=str.lower)
