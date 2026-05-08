import streamlit as st
from pathlib import Path
import uuid
from parser.resume_parser import parse_resume
from embeddings.chunking import chunk_resume_text
from embeddings.embedding_pipeline import generate_embeddings
from vectordb.store_embeddings import store_embeddings
from ranking.jd_matcher import match_jd_with_resumes
from ranking.ranking_engine import rank_candidates
from llm.evaluation_layer import generate_candidate_summary

st.set_page_config(
    page_title = "Streamlit.App",
    layout = "centered",
)

st.title("AI Resume Screening System")
st.write("Upload Resume (PDF or DOCX)")

# file loader
UPLOAD_FOLDER = "uploads"
Path(UPLOAD_FOLDER).mkdir(exist_ok=True)

# file uploaded
uploaded_file = st.file_uploader(
    "choose resume",
    type=["pdf", "docx"],
    # key=st.session_state.uploader_key
)

file_path = None
resume_text = None
chunks = []
embeddings = []

st.markdown("---")
st.subheader("Job Description Input")

jd_text = st.text_area(
    "Paste Job Description here",
    height=200
)

# save file
if uploaded_file is not None:
    file_path = Path(UPLOAD_FOLDER)/uploaded_file.name

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success(f"File uploaded successfully!")

    resume_text = parse_resume(file_path)

    st.subheader("Extracted Resume Text")
    st.text_area("", resume_text, height=300)

# parse resume
if resume_text:
    chunks = chunk_resume_text(resume_text)

    st.subheader("Resume Chunks")

    for i, chunk in enumerate(chunks):
        st.code(chunk)

    embeddings = generate_embeddings(chunks)

    st.write(f"Chunks: {len(chunks)}")
    st.write(f"Embedding Dim: {len(embeddings[0])}")

    store_embeddings(
        chunks=chunks,
        embeddings=embeddings,
        file_name=uploaded_file.name
    )

    st.success("Stored in ChromaDB!")

if jd_text and st.button("Find Matching Resumes"):

    results = match_jd_with_resumes(jd_text, top_k=5)

    ranked_candidates = rank_candidates(results, jd_text)

    st.subheader("Ranked Candidates")

    for index, candidate in enumerate(ranked_candidates, start=1):

        with st.container(border=True):

            st.markdown(f"### Candidate {index}")
            st.write("Source File:", candidate["metadata"].get("source_file", "N/A"))
            st.write("Chunk ID:", candidate["metadata"].get("chunk_id", "N/A"))

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric("Final ATS Score", f"{candidate['final_score']}%")

            with col2:
                st.metric("Skill Match", f"{candidate['skill_score']}%")

            with col3:
                st.metric("Experience Match", f"{candidate['experience_score']}%")

            st.write("Matched Resume Content:")
            st.code(candidate["matched_chunk"])
            
            evaluation = generate_candidate_summary(candidate, jd_text)

            st.subheader("AI Evaluation")
            st.write(evaluation)

            with st.expander("View Score Breakdown"):
                st.write("Semantic Score:", f"{candidate['semantic_score']}%")
                st.write("Matched Skills:", candidate["matched_skills"])
                st.write("JD Skills:", candidate["jd_skills"])
                st.write("Resume Skills:", candidate["resume_skills"])
                st.write("JD Experience:", candidate["jd_years"])
                st.write("Resume Experience:", candidate["resume_years"])

            with st.expander("View Matched Resume Chunk"):
                st.code(candidate["matched_chunk"])

            with st.expander("View Metadata"):
                st.json(candidate["metadata"])

        # st.write("Recommendation:")
        # st.success(evaluation["recommendation"])

        # st.write("Candidate Summary:")
        # st.write(evaluation["summary"])

        # st.write("Strengths:")
        # st.write(evaluation["strengths"])

        # st.write("Missing Skills:")
        # st.write(evaluation["missing_skills"])

        # st.write("Experience Gap:")
        # st.write(evaluation["experience_gap"])

        # st.write("Matched Resume Chunk:")
        # st.code(candidate["matched_chunk"])

        # st.write("Metadata:")
        # st.json(candidate["metadata"])

        # st.markdown("---")
