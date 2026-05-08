# AI Resume Screening System

A Streamlit app that screens resumes against a job description using resume parsing, text embeddings, vector search, scoring, and an OpenAI-powered candidate summary.

## Features

- Upload resumes in PDF or DOCX format
- Extract and clean resume text
- Split resume text into chunks
- Generate semantic embeddings
- Store and search resume chunks with ChromaDB
- Rank candidates using semantic, skill, and experience matching
- Generate recruiter-style candidate evaluations with OpenAI

## Project Structure

```text
resume_screeing_system/
|-- app.py
|-- embeddings/
|-- llm/
|-- parser/
|-- ranking/
|-- vectordb/
|-- requirements.txt
`-- README.md
```

## Setup

1. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

The `.env` file is ignored by Git and should not be pushed to GitHub.

## Run the App

```powershell
streamlit run app.py
```

Then open the local Streamlit URL shown in the terminal.

## Notes

- Uploaded resumes are saved in `uploads/`.
- ChromaDB data is saved in `chroma_db/`.
- Both `uploads/` and `chroma_db/` are ignored by Git because they are generated/local data.
