import pandas as pd
import re

df = pd.read_csv("data/tmu_faq.csv")

def clean_text(text):
    return re.sub(r"[^a-zA-Z0-9 ]", "", str(text).lower())

def get_answer(user_question):
    user_question = clean_text(user_question)

    for _, row in df.iterrows():
        keywords = str(row["keywords"]).split(",")

        for kw in keywords:
            if clean_text(kw) in user_question:
                return row["answer"]

    return "Sorry, this information is not available. Please contact the admission office."
