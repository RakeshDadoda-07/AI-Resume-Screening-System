import os
import sys
import unittest
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(BASE_DIR, "src"))

from resume_parser import extract_skills
from matching_engine import calculate_match_score
from candidate_ranker import rank_candidates


class TestResumeScreening(unittest.TestCase):

    def test_skill_extraction(self):
        text = "Python, SQL, Machine Learning and Pandas"
        skills = extract_skills(text)

        self.assertIn("python", skills)
        self.assertIn("sql", skills)
        self.assertIn("machine learning", skills)

    def test_matching_score(self):
        resume = "Python SQL Machine Learning Pandas"
        job = "Python SQL Machine Learning"

        score = calculate_match_score(resume, job)

        self.assertGreater(score, 0)
        self.assertLessEqual(score, 100)

    def test_empty_resume(self):
        score = calculate_match_score(
            "",
            "Python Data Analyst SQL"
        )

        self.assertEqual(score, 0.0)

    def test_candidate_ranking(self):
        candidates = pd.DataFrame([
            {
                "Name": "Candidate A",
                "Email": "a@example.com",
                "Education": "B.Sc",
                "Experience": 2,
                "Resume_Text": "Python SQL Machine Learning",
                "Skills": "Python, SQL, Machine Learning"
            },
            {
                "Name": "Candidate B",
                "Email": "b@example.com",
                "Education": "B.Com",
                "Experience": 1,
                "Resume_Text": "Excel Accounting",
                "Skills": "Excel"
            }
        ])

        job = "Python SQL Machine Learning"

        result = rank_candidates(candidates, job)

        self.assertEqual(len(result), 2)
        self.assertEqual(result.iloc[0]["Name"], "Candidate A")
        self.assertEqual(result.iloc[0]["Rank"], 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
