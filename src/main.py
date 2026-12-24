import os
import sys
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from candidate_ranker import rank_candidates


DATA_PATH = os.path.join(
    BASE_DIR, "data", "raw", "sample_candidates.csv"
)

OUTPUT_PATH = os.path.join(
    BASE_DIR, "reports", "candidate_ranking.csv"
)


def main():
    print("=" * 60)
    print("AI RESUME SCREENING SYSTEM")
    print("=" * 60)

    candidates = pd.read_csv(DATA_PATH)

    print("\nTotal Candidates:", len(candidates))

    job_description = input(
        "\nEnter Job Description:\n"
    ).strip()

    if not job_description:
        print("Error: Job Description cannot be empty.")
        return

    ranked_candidates = rank_candidates(
        candidates,
        job_description
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    ranked_candidates.to_csv(
        OUTPUT_PATH,
        index=False
    )

    print("\nCANDIDATE RANKING RESULTS")
    print("=" * 60)

    print(
        ranked_candidates[
            ["Rank", "Name", "Match_Score",
             "Matched_Skills", "Experience"]
        ].to_string(index=False)
    )

    print("\nReport saved at:", OUTPUT_PATH)
    print("\nScreening completed successfully!")


if __name__ == "__main__":
    main()
