import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s+#.]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def calculate_match_score(resume_text, job_description):
    resume_text = clean_text(resume_text)
    job_description = clean_text(job_description)

    if not resume_text or not job_description:
        return 0.0

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 2)
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)


def match_candidate(resume_text, job_description, resume_skills=None):
    score = calculate_match_score(
        resume_text,
        job_description
    )

    matched_skills = []

    if resume_skills:
        jd_lower = job_description.lower()

        for skill in resume_skills:
            if skill.lower() in jd_lower:
                matched_skills.append(skill)

    return {
        "match_score": score,
        "matched_skills": matched_skills,
        "total_matched_skills": len(matched_skills)
    }
