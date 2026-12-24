import os
import sys
import joblib
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "sample_candidates.csv")
MODEL_DIR = os.path.join(BASE_DIR, "models")

os.makedirs(MODEL_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)

texts = df["Resume_Text"].fillna("").astype(str).tolist()
texts = [text.strip() for text in texts if text.strip()]

if not texts:
    raise ValueError("No resume text available for training.")

vectorizer = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1, 2)
)

tfidf_matrix = vectorizer.fit_transform(texts)

model_path = os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl")
joblib.dump(vectorizer, model_path)

metadata = {
    "model_type": "TF-IDF Vectorizer",
    "training_records": len(texts),
    "feature_count": len(vectorizer.get_feature_names_out()),
    "matrix_shape": tfidf_matrix.shape
}

joblib.dump(metadata, os.path.join(MODEL_DIR, "model_metadata.pkl"))

print("TF-IDF MODEL TRAINING COMPLETED")
print("Training resumes:", len(texts))
print("Feature count:", metadata["feature_count"])
print("Matrix shape:", metadata["matrix_shape"])
print("Saved model:", model_path)
