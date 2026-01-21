import re
from urduhack import normalize

def clean_urdu_text(text):
    if not isinstance(text, str):
        return ""

    text = normalize(text)
    text = re.sub(r"http\S+|www\S+", " ", text)
    text = re.sub(r"@", " ", text)
    text = re.sub(r"#", " ", text)
    text = re.sub(r'(.)\1{2,}', r'\1\1', text)
    text = re.sub(r"[^\u0600-\u06FF0-9\s۔،？！]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    text = text.replace("ي", "ی").replace("ك", "ک").replace("ۀ", "ہ")
    text = text.replace("ة", "ہ").replace("ؤ", "و").replace("إ", "ا")

    return text
