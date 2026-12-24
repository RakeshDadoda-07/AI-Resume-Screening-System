# AI Resume Screening System
## Project Report

### 1. Introduction
The AI Resume Screening System is a recruitment support application that analyzes candidate resumes and compares them with job descriptions using Natural Language Processing and Machine Learning techniques.

### 2. Problem Statement
Manual resume screening is time-consuming when organizations receive large numbers of applications. This project helps organize and rank resumes based on their textual relevance to a given job description.

### 3. Objectives
- Extract text from PDF resumes.
- Identify relevant technical skills.
- Compare resumes with job descriptions.
- Rank candidates using similarity scores.
- Generate candidate analytics and reports.

### 4. Technologies Used
- Python 3.8
- Pandas and NumPy
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity
- PyPDF2
- Streamlit
- Plotly and Matplotlib

### 5. System Modules
1. Resume Parser
2. Skill Extraction
3. Resume Matching Engine
4. Candidate Ranking
5. Candidate Analytics
6. Streamlit Dashboard
7. Automated Testing

### 6. Methodology
PDF resumes are processed to extract textual information. Relevant skills are identified using predefined skill keywords. TF-IDF vectorization and cosine similarity are used to compare resume text with the job description. Candidates are then ranked according to their matching scores.

### 7. Results
The system successfully processed sample PDF resumes and extracted candidate skills.

The candidate ranking module generated similarity scores and sorted candidates according to relevance.

Four automated unit tests passed successfully.

### 8. Limitations
- Scanned image-based PDFs may require OCR.
- Skill extraction currently uses predefined keywords.
- Education and experience extraction from uploaded PDFs is not fully implemented.
- Similarity scores are not probabilities of hiring success.

### 9. Future Scope
- Advanced NLP-based semantic matching.
- OCR support for scanned resumes.
- Automatic education and experience extraction.
- Database integration.
- Secure recruiter authentication.
- Improved candidate analytics.

### 10. Conclusion
The AI Resume Screening System demonstrates how NLP and machine learning can support recruitment workflows by extracting resume information, identifying skills, comparing candidates with job descriptions, and generating ranking reports.

Final recruitment decisions must always involve human review.
