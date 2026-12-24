# AI Resume Screening System

An AI-powered recruitment support application that extracts information from PDF resumes, identifies relevant skills, and ranks candidates based on their relevance to a given job description.

## Project Overview

Manual resume screening can be time-consuming when organizations receive large numbers of applications.

This project uses Natural Language Processing (NLP) and machine learning techniques to help recruiters organize candidate information and compare resumes against job requirements.

The system generates candidate matching scores and ranking reports to support human-led recruitment decisions.

## Key Features

- PDF resume text extraction
- Automatic technical skill identification
- TF-IDF-based text vectorization
- Cosine similarity matching
- Candidate ranking based on matching scores
- Candidate analytics dashboard
- Skill frequency analysis
- CSV report generation
- Automated unit testing

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.8 |
| Data Analysis | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF, Cosine Similarity |
| PDF Processing | PyPDF2 |
| Dashboard | Streamlit |
| Visualization | Plotly, Matplotlib |
| Model Storage | Joblib |
| Testing | Python unittest |

## Project Structure

```text
AI-Resume-Screening-System/
│
├── app/
│   └── app.py
│
├── data/
│   ├── raw/
│   └── sample_resumes/
│
├── docs/
│   └── PROJECT_REPORT.md
│
├── models/
│   ├── model_metadata.pkl
│   └── tfidf_vectorizer.pkl
│
├── notebooks/
│   ├── resume_analysis.ipynb
│   └── resume_analysis_executed.ipynb
│
├── reports/
│   └── candidate_ranking.csv
│
├── src/
│   ├── analytics.py
│   ├── candidate_ranker.py
│   ├── matching_engine.py
│   ├── resume_parser.py
│   ├── train_vectorizer.py
│   └── main.py
│
├── tests/
│   └── test_resume_screening.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/AI-Resume-Screening-System.git
cd AI-Resume-Screening-System
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the Streamlit dashboard:

```bash
streamlit run app/app.py
```

The dashboard will open in your browser.

## Run Tests

Execute the automated test suite:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### Test Results

- Total automated tests: 4
- Passed: 4
- Failed: 0
- Status: All tests passed

## Methodology

1. Extract text from PDF resumes.
2. Identify skills using predefined keywords.
3. Convert resume and job description text into TF-IDF vectors.
4. Calculate cosine similarity scores.
5. Rank candidates based on matching scores.
6. Generate candidate analytics and reports.

## Limitations

- Scanned image-based PDFs may require OCR.
- Skill extraction currently uses predefined keywords.
- Education and experience extraction is not fully implemented.
- Similarity scores do not represent hiring probabilities.

## Future Improvements

- Semantic matching using advanced NLP models
- OCR support for scanned resumes
- Improved education and experience extraction
- Database integration
- Recruiter authentication
- Enhanced candidate analytics

## Responsible Use

This application is designed as a recruitment support tool, not an automated hiring decision system.

Candidate rankings should be reviewed by humans. Similarity scores should not be treated as measures of candidate quality or hiring suitability.

## Author

**Rakesh Dadoda**

B.Sc. Data Science | Data Analytics | Python | Machine Learning

GitHub: https://github.com/RakeshDadoda-07