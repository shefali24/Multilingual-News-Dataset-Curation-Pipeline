import re, pandas as pd

def mask_pii(text):
    if pd.isna(text) or not str(text).strip():
        return text
    txt = str(text)
    txt = re.sub(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', '[EMAIL]', txt)
    txt = re.sub(r'https?://\S+|www\.\S+', '[URL]', txt)
    txt = re.sub(r'(?:\+91[\-\s]?)?[6-9]\d{9}|\b\d{3}[-\s]\d{3}[-\s]\d{4}\b', '[PHONE]', txt)
    txt = re.sub(r'\b\d{12}\b', '[12DIGIT]', txt)
    return txt
