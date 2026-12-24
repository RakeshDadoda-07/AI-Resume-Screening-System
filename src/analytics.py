import pandas as pd


def generate_candidate_analytics(ranked_df):

    if ranked_df.empty:
        return {}

    analytics = {
        "total_candidates": len(ranked_df),
        "average_match_score": round(
            ranked_df["Match_Score"].mean(), 2
        ),
        "highest_match_score": round(
            ranked_df["Match_Score"].max(), 2
        ),
        "lowest_match_score": round(
            ranked_df["Match_Score"].min(), 2
        ),
        "top_candidate": ranked_df.iloc[0]["Name"]
    }

    skill_counts = {}

    for skills in ranked_df["Matched_Skills"].dropna():

        for skill in str(skills).split(","):

            skill = skill.strip()

            if skill:
                skill_counts[skill] = (
                    skill_counts.get(skill, 0) + 1
                )

    skill_df = pd.DataFrame(
        list(skill_counts.items()),
        columns=["Skill", "Candidate_Count"]
    )

    if not skill_df.empty:
        skill_df = skill_df.sort_values(
            by="Candidate_Count",
            ascending=False
        ).reset_index(drop=True)

    return {
        "summary": analytics,
        "skill_analysis": skill_df
    }
