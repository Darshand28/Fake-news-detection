
import streamlit as st
import pickle
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "model" / "fake_news_model.pkl"
VECTORIZER_PATH = BASE_DIR / "model" / "tfidf_vectorizer.pkl"

# Page configuration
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
    "Educational project only. This application does not "
    "verify whether a news claim is actually true."
)

# Check model files
if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
    st.error("Model files not found. Please train the model first.")
    st.code("python train_model.py")
    st.stop()

# Load model
@st.cache_resource
def load_model():
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)

    with open(VECTORIZER_PATH, "rb") as f:
        vectorizer = pickle.load(f)

    return model, vectorizer

model, vectorizer = load_model()

# User input
news_text = st.text_area(
    "Enter News Text",
    placeholder="Paste your news article here...",
    height=180
)

# Analyze button
if st.button("Analyze News", use_container_width=True):

    if len(news_text.strip()) < 20:

        st.info("Please enter at least 20 characters.")

    else:

        # Convert text into features
        features = vectorizer.transform([news_text])

        # Prediction
        result = model.predict(features)[0]

        st.subheader("Prediction Result")

        if result == "fake":

            st.error("FAKE-LIKE TEXT PATTERN")

        else:

            st.success("REAL-LIKE TEXT PATTERN")

        # Show model scores
        scores = model.predict_proba(features)[0]

        st.write("Model classification scores:")

        for label, score in zip(model.classes_, scores):

            st.write(
                f"{label.upper()}: {score * 100:.2f}%"
            )

            st.progress(float(score))

        st.info(
            "Always verify important news using "
            "multiple reliable sources."
        )

# Working process
with st.expander("How does this project work?"):

    st.write("""
    1. User enters news text.
    2. TF-IDF converts text into numerical features.
    3. Logistic Regression analyses learned patterns.
    4. The model predicts a text label.
    5. The application displays the result.
    """)

st.caption("Developed using Python, NLP and Machine Learning")
