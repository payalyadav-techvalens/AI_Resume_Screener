import re

def clean_resume_text(text):

    # remove extra spaces
    text = re.sub(r"\s+", " ", text)

    # remove multiple newlines
    text = re.sub(r"\n+", "\n", text)

    return text.strip()