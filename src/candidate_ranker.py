import pandas as pd
from matching_engine import match_candidate


def rank_candidates(candidates_df, job_description):
    results = []

    for _, candidate in candidates_df.iterrows():

        resume_text = str(candidate["Resume_Text"])
        skills_text = str(candidate["Skills"])

        resume_skills = [
            skill.strip()
            for skill in skills_text.split(",")
            if skill.strip()
        ]

        match_result = match_candidate(
            resume_text,
            job_description,
            resume_skills
        )

        results.append({
            "Name": candidate["Name"],
            "Email": candidate["Email"],
            "Education": candidate["Education"],
            "Experience": candidate["Experience"],
            "Match_Score": match_result["match_score"],
            "Matched_Skills": ", ".join(
                match_result["matched_skills"]
            ),
            "Total_Matched_Skills": match_result["total_matched_skills"]
        })

    ranked_df = pd.DataFrame(results)

    ranked_df = ranked_df.sort_values(
        by="Match_Score",
        ascending=False
    ).reset_index(drop=True)

    ranked_df.insert(
        0,
        "Rank",
        range(1, len(ranked_df) + 1)
    )

    return ranked_df
