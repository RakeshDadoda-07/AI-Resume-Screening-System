import json

notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# AI Resume Screening System - Analysis\n",
                "\n",
                "This notebook explores the sample candidate dataset, skill distribution, education background and trained TF-IDF vectorizer."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "import os\n",
                "import pandas as pd\n",
                "import matplotlib.pyplot as plt\n",
                "import joblib\n",
                "\n",
                "BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(os.getcwd()))) if os.path.basename(os.getcwd()) == 'notebooks' else os.getcwd()\n",
                "DATA_PATH = os.path.join(BASE_DIR, 'data', 'raw', 'sample_candidates.csv')\n",
                "MODEL_PATH = os.path.join(BASE_DIR, 'models', 'tfidf_vectorizer.pkl')\n",
                "df = pd.read_csv(DATA_PATH)\n",
                "print('Dataset shape:', df.shape)\n",
                "df.head()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": ["## 1. Dataset Overview"]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "df.info()\n",
                "display(df.describe(include='all'))\n",
                "print('Missing values:')\n",
                "display(df.isnull().sum())"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": ["## 2. Candidate Experience"]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "df['Experience'].value_counts().sort_index().plot(kind='bar')\n",
                "plt.title('Candidate Experience Distribution')\n",
                "plt.xlabel('Experience (Years)')\n",
                "plt.ylabel('Number of Candidates')\n",
                "plt.tight_layout()\n",
                "plt.show()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": ["## 3. Most Common Skills"]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "all_skills = df['Skills'].dropna().str.split(',').explode().str.strip()\n",
                "skill_counts = all_skills.value_counts()\n",
                "display(skill_counts.to_frame('Candidate_Count'))\n",
                "skill_counts.head(10).plot(kind='bar')\n",
                "plt.title('Top Candidate Skills')\n",
                "plt.xlabel('Skill')\n",
                "plt.ylabel('Candidate Count')\n",
                "plt.xticks(rotation=45, ha='right')\n",
                "plt.tight_layout()\n",
                "plt.show()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": ["## 4. Education Distribution"]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "education_counts = df['Education'].value_counts()\n",
                "display(education_counts.to_frame('Candidate_Count'))\n",
                "education_counts.plot(kind='bar')\n",
                "plt.title('Candidate Education Background')\n",
                "plt.xlabel('Education')\n",
                "plt.ylabel('Number of Candidates')\n",
                "plt.xticks(rotation=45, ha='right')\n",
                "plt.tight_layout()\n",
                "plt.show()"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": ["## 5. Load the Saved TF-IDF Vectorizer"]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "vectorizer = joblib.load(MODEL_PATH)\n",
                "print('Vectorizer loaded successfully.')\n",
                "print('Vocabulary size:', len(vectorizer.get_feature_names_out()))\n",
                "resume_matrix = vectorizer.transform(df['Resume_Text'].fillna('').astype(str))\n",
                "print('Resume feature matrix shape:', resume_matrix.shape)"
            ]
        },
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "## 6. Key Findings and Limitations\n",
                "\n",
                "- This is a small sample dataset containing five candidates.\n",
                "- Skill counts show the skills listed in the sample candidate records.\n",
                "- TF-IDF converts resume text into numerical features for text analysis.\n",
                "- This vectorizer is not a supervised hiring classifier.\n",
                "- Similarity scores are not hiring probabilities. Final candidate decisions require human review."
            ]
        }
    ],
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "name": "python",
            "version": "3.8"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 5
}

with open("notebooks/resume_analysis.ipynb", "w", encoding="utf-8") as file:
    json.dump(notebook, file, indent=2)

print("Analysis notebook created successfully!")
