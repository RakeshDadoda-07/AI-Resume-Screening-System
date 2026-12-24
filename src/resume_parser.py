import re
import PyPDF2

SKILLS = [
    "python", "sql", "machine learning", "deep learning",
    "nlp", "tensorflow", "pytorch", "pandas",
    "numpy", "scikit-learn", "excel", "power bi",
    "tableau", "java", "spring boot", "statistics",
    "data visualization", "data analysis"
]

def extract_text_from_pdf(pdf_path):
    text = ""

    with open(pdf_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:
            text += page.extract_text() or ""

    return text


def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILLS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

        if re.search(pattern, text):
            found_skills.append(skill)

    return found_skills


def process_resume(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    skills = extract_skills(text)

    return {
        "resume_text": text,
        "skills": skills,
        "total_skills": len(skills)
    }
