from pathlib import Path

from parser.pdf_parser import extract_text_from_pdf
from parser.docx_parser import parse_docx
from parser.text_cleaner import clean_resume_text

def parse_resume(file_path):
    file_extension = Path(file_path).suffix.lower()
   
    # PDF Parsing
    if file_extension == ".pdf":
        raw_text = extract_text_from_pdf(file_path)

    # DOCX Parsing
    elif file_extension == ".docx":
        raw_text = parse_docx(file_path)

    else:
        raise ValueError("Unsupported File Format")

    cleaned_text = clean_resume_text(raw_text)

    return cleaned_text