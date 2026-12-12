
from pathlib import Path

import pandas as pd
import streamlit as st

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Project path
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "news.csv"

# Page settings
st.set_page_config(
    page_title="Fake News Detection",
    page_icon="📰",
    layout="centered"
)

# Application title
st.title("📰 Fake News Detection System")
st.subheader("Using Machine Learning and NLP")

st.write(
    "Enter a news headline or article below "
    "to classify its text pattern."
)

st.warning(
    "Educational project only. This application "
    "does not verify whether a news claim is true."
)

# Load and train model automatically
@st.cache_resource
def train_model():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    data = pd.read_csv(DATA_PATH)

    if not {"text", "label"}.issubset(data.columns):
        raise ValueError(
            "CSV must contain text and label columns."
        )

    data = data.dropna(subset=["text", "label"]).copy()

    data["text"] = data["text"].astype(str).str.strip()
    data["label"] = (
        data["label"].astype(str).str.strip().str.lower()
    )

    data = data[data["text"] != ""]

    if set(data["label"].unique()) != {"fake", "real"}:
        raise ValueError(
            "Dataset must contain both fake and real labels."
        )

    if data["label"].value_counts().min() < 2:
        raise ValueError(
            "Add at least two examples for each label."
        )

    # Convert text into numerical features
    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=10000,
        ngram_range=(1, 2)
    )

    X = vectorizer.fit_transform(data["text"])
    y = data["label"]

    # Train machine learning model
    model = LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    )

    model.fit(X, y)

    return model, vectorizer


# Train model
try:

    with st.spinner("Training machine learning model..."):
        model, vectorizer = train_model()

    st.success("Machine Learning Model Loaded Successfully!")

except Exception as e:

    st.error(f"Application Error: {e}")
    st.stop()


# News input
news_text = st.text_area(
    "Enter News Text",
    placeholder="Paste your news article here...",
    height=180
)


# Analyze news
if st.button("Analyze News", use_container_width=True):

    if len(news_text.strip()) < 20:

        st.info("Please enter at least 20 characters.")

    else:

        features = vectorizer.transform([news_text])

        prediction = model.predict(features)[0]

        st.subheader("Prediction Result")

        if prediction == "fake":

            st.error("FAKE-LIKE TEXT PATTERN")

        else:

            st.success("REAL-LIKE TEXT PATTERN")

        # Display model scores
        scores = model.predict_proba(features)[0]

        st.write("Model Classification Scores")

        for label, score in zip(model.classes_, scores):

            st.write(
                f"{label.upper()}: {score * 100:.2f}%"
            )

            st.progress(float(score))

        st.info(
            "This is an educational text classification result, "
            "not proof that a news claim is true. "
            "Always verify news using reliable sources."
        )


# Working process
with st.expander("How does this project work?"):

    st.write("""
    1. Load news dataset using Pandas.
    2. Convert text using TF-IDF.
    3. Train Logistic Regression.
    4. Analyse user-entered news.
    5. Display prediction results.
    """)

st.caption(
    "Developed using Python, NLP and Machine Learning"
)
