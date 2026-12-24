import os
import sys
import pandas as pd
import streamlit as st
import PyPDF2

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "src"))

from candidate_ranker import rank_candidates
from resume_parser import extract_skills
from analytics import generate_candidate_analytics

DATA_PATH = os.path.join(
    BASE_DIR, "data", "raw", "sample_candidates.csv"
)

st.set_page_config(
    page_title="AI Resume Screening System",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume Screening System")
st.caption("NLP-based Resume Screening and Candidate Analytics")

st.sidebar.header("Resume Screening")

source = st.sidebar.radio(
    "Choose Resume Source",
    ["Sample Candidates", "Upload PDF Resumes"]
)

st.sidebar.info(
    "TF-IDF similarity and skill matching support human resume review."
)

st.subheader("Job Description")

job_description = st.text_area(
    "Enter Job Description:",
    height=180
)

candidates = None

if source == "Sample Candidates":

    candidates = pd.read_csv(DATA_PATH)

else:

    uploaded_files = st.file_uploader(
        "Upload PDF Resumes",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        records = []

        for uploaded_file in uploaded_files:

            try:
                reader = PyPDF2.PdfReader(uploaded_file)
                resume_text = ""

                for page in reader.pages:
                    resume_text += page.extract_text() or ""

                skills = extract_skills(resume_text)

                records.append({
                    "Name": os.path.splitext(uploaded_file.name)[0],
                    "Email": "",
                    "Education": "Not extracted",
                    "Experience": 0,
                    "Resume_Text": resume_text,
                    "Skills": ", ".join(skills)
                })

            except Exception as error:
                st.warning(
                    "Could not process " +
                    uploaded_file.name + ": " + str(error)
                )

        if records:
            candidates = pd.DataFrame(records)
            st.success(
                str(len(candidates)) +
                " PDF resume(s) processed successfully."
            )

if st.button("Screen Candidates", type="primary"):

    if not job_description.strip():
        st.warning("Please enter a Job Description.")

    elif candidates is None or candidates.empty:
        st.warning("Please upload or select candidate resumes.")

    else:

        ranked = rank_candidates(candidates, job_description)

        st.success("Resume screening completed!")

        st.subheader("Candidate Ranking")

        st.dataframe(
            ranked,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Candidate Match Scores")

        st.bar_chart(
            ranked.set_index("Name")["Match_Score"]
        )

        analytics = generate_candidate_analytics(ranked)
        summary = analytics["summary"]

        st.divider()
        st.header("Advanced Candidate Analytics")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Candidates",
            summary["total_candidates"]
        )

        col2.metric(
            "Average Match Score",
            str(summary["average_match_score"]) + "%"
        )

        col3.metric(
            "Highest Match Score",
            str(summary["highest_match_score"]) + "%"
        )

        col4.metric(
            "Lowest Match Score",
            str(summary["lowest_match_score"]) + "%"
        )

        st.subheader("Top Matching Candidate")

        st.success(summary["top_candidate"])

        st.subheader("Skill Frequency Analysis")

        skill_df = analytics["skill_analysis"]

        if not skill_df.empty:

            st.bar_chart(
                skill_df.set_index("Skill")["Candidate_Count"]
            )

            st.dataframe(
                skill_df,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No matching skills found.")

        csv_data = ranked.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Candidate Ranking Report",
            data=csv_data,
            file_name="candidate_ranking.csv",
            mime="text/csv"
        )

        st.info(
            "Match scores indicate text similarity, not hiring probability. "
            "Final hiring decisions require human review."
        )

else:
    st.info("Enter a Job Description and select candidate resumes.")

