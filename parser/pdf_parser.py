from pypdf import PdfReader

def extract_text_from_pdf(file_path):
    text = ""
    try:
        reader = PdfReader(file_path)

        for page in reader.pages:
            extracted_text = page.extract_text()

        if extracted_text:
            text += extracted_text + "\n"
        
    except Exception as e:
        print(f"Error extracting text from PDF: {e}")

    return text
