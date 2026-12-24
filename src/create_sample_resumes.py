import os
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

OUTPUT_DIR = "data/sample_resumes"
os.makedirs(OUTPUT_DIR, exist_ok=True)

resumes = [
    {
        "filename": "aarav_data_analyst.pdf",
        "name": "Aarav Sharma",
        "email": "aarav@example.com",
        "title": "Data Analyst",
        "skills": "Python, SQL, Machine Learning, Pandas, NumPy, Scikit-learn, Excel, Statistics, Data Visualization",
        "education": "B.Sc Data Science",
        "experience": "2 years",
        "summary": "Experienced Data Analyst skilled in Python, SQL, data analysis, predictive analytics and data visualization. Worked on customer analytics and business reporting projects."
    },
    {
        "filename": "priya_ai_engineer.pdf",
        "name": "Priya Patel",
        "email": "priya@example.com",
        "title": "AI and ML Engineer",
        "skills": "Python, Deep Learning, NLP, TensorFlow, PyTorch, Machine Learning, NumPy, Pandas",
        "education": "B.Tech Computer Science",
        "experience": "3 years",
        "summary": "AI Engineer experienced in natural language processing, deep learning, neural networks and machine learning model development."
    },
    {
        "filename": "rahul_business_analyst.pdf",
        "name": "Rahul Verma",
        "email": "rahul@example.com",
        "title": "Business Analyst",
        "skills": "SQL, Excel, Power BI, Tableau, Statistics, Data Analysis, Data Visualization",
        "education": "B.Com",
        "experience": "1 year",
        "summary": "Business Analyst skilled in SQL, Excel, Power BI dashboards, business reporting, data analysis and visualization."
    }
]

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "ResumeTitle",
    parent=styles["Title"],
    textColor=colors.darkblue,
    fontSize=20
)

heading_style = ParagraphStyle(
    "SectionHeading",
    parent=styles["Heading2"],
    textColor=colors.darkblue
)

for resume in resumes:

    path = os.path.join(OUTPUT_DIR, resume["filename"])
    doc = SimpleDocTemplate(path, pagesize=A4)

    story = []

    story.append(Paragraph(resume["name"], title_style))
    story.append(Paragraph(resume["email"], styles["Normal"]))
    story.append(Spacer(1, 15))

    story.append(Paragraph("Professional Title", heading_style))
    story.append(Paragraph(resume["title"], styles["Normal"]))

    story.append(Paragraph("Professional Summary", heading_style))
    story.append(Paragraph(resume["summary"], styles["Normal"]))

    story.append(Paragraph("Technical Skills", heading_style))
    story.append(Paragraph(resume["skills"], styles["Normal"]))

    story.append(Paragraph("Education", heading_style))
    story.append(Paragraph(resume["education"], styles["Normal"]))

    story.append(Paragraph("Experience", heading_style))
    story.append(Paragraph(resume["experience"], styles["Normal"]))

    doc.build(story)

    print("Created:", path)

print("\nAll sample PDF resumes generated successfully!")

