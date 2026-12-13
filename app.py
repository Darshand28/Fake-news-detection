

from pathlib import Path
from datetime import datetime
import io

import pandas as pd
import streamlit as st

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="TruthLens AI | Fake News Detection",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "news.csv"


# ==================================================
# 2. CUSTOM DARK THEME
# ==================================================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(135deg, #0b1020, #111c38);
    color: #f8fafc;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #26344f;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.hero {
    background: linear-gradient(120deg, #312e81, #1d4ed8);
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 25px;
    border: 1px solid #475569;
}

.hero h1 {
    color: white;
    font-size: 42px;
    margin-bottom: 8px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.metric-card {
    background: #1e293b;
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    color: #94a3b8;
    font-size: 14px;
}

.metric-value {
    color: white;
    font-size: 30px;
    font-weight: bold;
    margin-top: 8px;
}

.result-card {
    background: #1e293b;
    padding: 28px;
    border-radius: 18px;
    border: 1px solid #475569;
    text-align: center;
}

.result-fake {
    color: #fb7185;
    font-size: 30px;
    font-weight: bold;
}

.result-real {
    color: #4ade80;
    font-size: 30px;
    font-weight: bold;
}

.section-card {
    background: #1e293b;
    border: 1px solid #334155;
    padding: 22px;
    border-radius: 16px;
}

.footer {
    text-align: center;
    color: #94a3b8;
    padding: 25px;
    margin-top: 35px;
}

.stTextArea textarea {
    background: #f8fafc !important;
    color: #111827 !important;
    border-radius: 12px !important;
}

.stButton button {
    border-radius: 10px;
    font-weight: bold;
    min-height: 42px;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. SESSION STATE
# ==================================================

if "history" not in st.session_state:
    st.session_state.history = []

if "latest_result" not in st.session_state:
    st.session_state.latest_result = None


# ==================================================
# 4. TRAIN MACHINE LEARNING MODEL
# ==================================================

@st.cache_resource
def train_model():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    data = pd.read_csv(DATA_PATH)

    required_columns = {"text", "label"}

    if not required_columns.issubset(data.columns):
        raise ValueError(
            "Dataset must contain text and label columns."
        )

    data = data.dropna(
        subset=["text", "label"]
    ).copy()

    data["text"] = (
        data["text"].astype(str).str.strip()
    )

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
            "At least two examples of each label are required."
        )

    vectorizer = TfidfVectorizer(
        stop_words="english",
        max_features=10000,
        ngram_range=(1, 2)
    )

    X = vectorizer.fit_transform(data["text"])
    y = data["label"]

    model = LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    )

    model.fit(X, y)

    return model, vectorizer, len(data)


try:

    with st.spinner("Loading TruthLens AI model..."):

        model, vectorizer, dataset_size = train_model()

except Exception as error:

    st.error("Unable to train the machine learning model.")

    st.exception(error)

    st.stop()


# ==================================================
# 5. SIDEBAR NAVIGATION
# ==================================================

with st.sidebar:

    st.title("📰 TruthLens AI")

    st.caption("SMART NEWS ANALYSIS PLATFORM")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "News Analyzer",
            "Prediction Chart",
            "News History"
        ],
        index=0
    )

    st.divider()

    st.subheader("🤖 ML TECHNOLOGY")

    st.write("• Python")
    st.write("• Streamlit")
    st.write("• Pandas")
    st.write("• TF-IDF")
    st.write("• Logistic Regression")

    st.divider()

    st.metric("Dataset Records", dataset_size)

    st.caption("5th Semester CSE Mini Project")


# ==================================================
# 6. COMMON STATISTICS
# ==================================================

history_df = pd.DataFrame(st.session_state.history)

total = len(st.session_state.history)

fake_count = sum(
    item["Prediction"] == "fake"
    for item in st.session_state.history
)

real_count = sum(
    item["Prediction"] == "real"
    for item in st.session_state.history
)


# ==================================================
# 7. DASHBOARD PAGE
# ==================================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>📰 Welcome to TruthLens AI</h1>
        <p>Smart Fake News Detection Using Machine Learning</p>
        <p>Analyze news text using Natural Language Processing
        and Logistic Regression.</p>
    </div>
    """, unsafe_allow_html=True)

    st.title("📊 Dashboard Overview")

    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (c1, "Total Analyses", total),
        (c2, "Fake-like Results", fake_count),
        (c3, "Real-like Results", real_count),
        (c4, "Dataset Records", dataset_size)
    ]

    for col, label, value in cards:

        with col:

            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    st.subheader("📈 Analysis Summary")

    if total > 0:

        chart_data = pd.DataFrame({
            "Category": ["Fake-like", "Real-like"],
            "Count": [fake_count, real_count]
        })

        st.bar_chart(
            chart_data.set_index("Category"),
            color="#818cf8"
        )

    else:

        st.info(
            "No news analyses yet. Visit News Analyzer to start."
        )

    st.divider()

    st.subheader("⚙️ How TruthLens AI Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="section-card">
            <h3>📥 01. Input</h3>
            <p>Enter or paste news text into the application.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card">
            <h3>🧠 02. Processing</h3>
            <p>TF-IDF extracts features and Logistic Regression
            classifies the text.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="section-card">
            <h3>📊 03. Output</h3>
            <p>View the classification result and model scores.</p>
        </div>
        """, unsafe_allow_html=True)

    st.warning(
        "This is an educational text classification system. "
        "It does not independently verify news facts."
    )


# ==================================================
# 8. NEWS ANALYZER PAGE
# ==================================================

elif page == "News Analyzer":

    st.title("🔍 News Analyzer")

    st.write(
        "Enter a news headline or article for analysis."
    )

    news_text = st.text_area(
        "News Content",
        placeholder="Paste your news article here...",
        height=230,
        key="news_input"
    )

    st.caption(
        f"Characters: {len(news_text)} | "
        f"Words: {len(news_text.split())}"
    )

    if st.button(
        "🚀 Analyze News",
        type="primary",
        use_container_width=True
    ):

        cleaned_text = news_text.strip()

        if len(cleaned_text) < 20:

            st.warning(
                "Please enter at least 20 characters."
            )

        else:

            with st.spinner("Analyzing news text..."):

                features = vectorizer.transform(
                    [cleaned_text]
                )

                prediction = model.predict(features)[0]

                scores = model.predict_proba(features)[0]

                fake_score = float(
                    scores[
                        list(model.classes_).index("fake")
                    ]
                ) * 100

                real_score = float(
                    scores[
                        list(model.classes_).index("real")
                    ]
                ) * 100

            result = {
                "Date": datetime.now().strftime(
                    "%d-%m-%Y %H:%M:%S"
                ),
                "News": cleaned_text,
                "Prediction": prediction,
                "Fake Score": round(fake_score, 2),
                "Real Score": round(real_score, 2),
                "Characters": len(cleaned_text),
                "Words": len(cleaned_text.split())
            }

            st.session_state.history.insert(0, result)

            st.session_state.latest_result = result

            st.success("News analysis completed!")

    # Display latest prediction

    latest = st.session_state.latest_result

    if latest is not None:

        st.divider()

        st.subheader("📋 Prediction Result")

        if latest["Prediction"] == "fake":

            st.markdown("""
            <div class="result-card">
                <div class="result-fake">
                    🚨 FAKE-LIKE TEXT PATTERN
                </div>
                <p>Classified as fake-like by the model.</p>
            </div>
            """, unsafe_allow_html=True)

        else:

            st.markdown("""
            <div class="result-card">
                <div class="result-real">
                    ✅ REAL-LIKE TEXT PATTERN
                </div>
                <p>Classified as real-like by the model.</p>
            </div>
            """, unsafe_allow_html=True)

        st.write("")

        a, b, c = st.columns(3)

        a.metric(
            "Fake-like Score",
            f'{latest["Fake Score"]:.2f}%'
        )

        b.metric(
            "Real-like Score",
            f'{latest["Real Score"]:.2f}%'
        )

        c.metric(
            "Word Count",
            latest["Words"]
        )

        st.subheader("📈 Classification Scores")

        score_df = pd.DataFrame({
            "Category": ["Fake-like", "Real-like"],
            "Score": [
                latest["Fake Score"],
                latest["Real Score"]
            ]
        })

        st.bar_chart(
            score_df.set_index("Category"),
            color="#818cf8"
        )

        st.info(
            "The classification scores represent the model's "
            "learned text-pattern scores, not the probability "
            "that the news is factually true."
        )


# ==================================================
# 9. PREDICTION CHART PAGE
# ==================================================

elif page == "Prediction Chart":

    st.title("📊 Prediction Analytics")

    st.write(
        "Visual summary of your news classification history."
    )

    if total == 0:

        st.info(
            "No prediction data available. Analyze news first."
        )

    else:

        col1, col2 = st.columns(2)

        with col1:

            st.metric("Total Analyses", total)

        with col2:

            st.metric(
                "Fake-like Percentage",
                f"{fake_count / total * 100:.1f}%"
            )

        st.divider()

        st.subheader("Fake-like vs Real-like")

        category_df = pd.DataFrame({
            "Category": ["Fake-like", "Real-like"],
            "Count": [fake_count, real_count]
        })

        st.bar_chart(
            category_df.set_index("Category"),
            color="#818cf8"
        )

        st.subheader("Classification Distribution")

        st.bar_chart(
            category_df.set_index("Category"),
            color="#a78bfa"
        )

        st.caption(
            "Charts show the analyses performed in this session."
        )


# ==================================================
# 10. NEWS HISTORY PAGE
# ==================================================

elif page == "News History":

    st.title("🕒 News Analysis History")

    st.write(
        "View and download your previous news analyses."
    )

    if total == 0:

        st.info(
            "Your analysis history is empty. "
            "Analyze some news to create history."
        )

    else:

        st.metric("Total History Records", total)

        st.divider()

        display_df = history_df[
            [
                "Date",
                "Prediction",
                "Fake Score",
                "Real Score",
                "Words"
            ]
        ]

        st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("📰 News Details")

        for index, item in enumerate(
            st.session_state.history
        ):

            with st.expander(
                f'{index + 1}. {item["Prediction"].upper()} - '
                f'{item["Date"]}'
            ):

                st.write("**News Text:**")

                st.write(item["News"])

                st.write(
                    f'Fake-like score: {item["Fake Score"]}%'
                )

                st.write(
                    f'Real-like score: {item["Real Score"]}%'
                )

        st.divider()

        # Download CSV

        csv_data = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="📥 Download History as CSV",
            data=csv_data,
            file_name="truthlens_history.csv",
            mime="text/csv",
            use_container_width=True
        )

        # Download TXT report

        report_text = "TRUTHLENS AI - NEWS HISTORY\n\n"

        for index, item in enumerate(
            st.session_state.history
        ):

            report_text += f"""
RECORD {index + 1}
Date: {item["Date"]}
Prediction: {item["Prediction"]}
Fake-like score: {item["Fake Score"]}%
Real-like score: {item["Real Score"]}%
News: {item["News"]}

--------------------------------
"""

        st.download_button(
            label="📄 Download History as TXT",
            data=report_text,
            file_name="truthlens_history.txt",
            mime="text/plain",
            use_container_width=True
        )

        # Clear history

        st.write("")

        if st.button(
            "🗑️ Clear All History",
            type="secondary"
        ):

            st.session_state.history = []

            st.session_state.latest_result = None

            st.rerun()


# ==================================================
# 11. FOOTER
# ==================================================

st.markdown("""
<div class="footer">
    <h3>📰 TruthLens AI</h3>
    <p>Fake News Detection Using Machine Learning and NLP</p>
    <p>5th Semester CSE Mini Project</p>
    <p>Developed using Python and Streamlit</p>
    <p>Educational purpose only | Verify news independently</p>
</div>
""", unsafe_allow_html=True)

