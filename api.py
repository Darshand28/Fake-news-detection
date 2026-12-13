
import streamlit as st
from api import fetch_news
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="TruthLens | Fake News Detection",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #f1f5f9;
}

header {
    background: transparent !important;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #111c30;
}

.hero {
    background: linear-gradient(120deg, #172554, #1e40af);
    padding: 35px;
    border-radius: 18px;
    margin-bottom: 25px;
    border: 1px solid #334e91;
}

.hero h1 {
    color: white;
    font-size: 36px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.stat-card {
    background: #172338;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #293b58;
}

.stat-card h2 {
    color: #60a5fa;
    font-size: 28px;
}

.stat-card p {
    color: #cbd5e1;
}

.news-card {
    background: #172338;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #293b58;
    margin-bottom: 16px;
}

.news-card h3 {
    color: #93c5fd;
}

.news-card p {
    color: #cbd5e1;
}

.stButton > button {
    background: #2563eb;
    color: white;
    border-radius: 9px;
    border: none;
    min-height: 45px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #1d4ed8;
    color: white;
    border: none;
}

</style>
""", unsafe_allow_html=True)


# ---------------- API KEY ----------------
try:
    API_KEY = st.secrets.get("GNEWS_API_KEY", "")
except Exception:
    API_KEY = ""


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.title("🔍 TruthLens")

    st.caption("AI-Powered News Intelligence")

    st.divider()

    page = st.radio(
        "Navigation",
        ["🏠 Dashboard", "📰 News Analysis", "ℹ️ About"]
    )

    st.divider()

    st.caption("PROJECT STATUS")
    st.success("Application Online")

    st.caption("Version 1.0.0")


# ---------------- DASHBOARD ----------------
if page == "🏠 Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🔍 TruthLens</h1>
        <p>Intelligent News Analysis & Fake News Detection Platform</p>
        <p>Explore news and evaluate information using AI.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📊 Dashboard Overview")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="stat-card">
            <p>Platform</p>
            <h2>ONLINE</h2>
            <p>System status</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="stat-card">
            <p>Technology</p>
            <h2>Python</h2>
            <p>Backend framework</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="stat-card">
            <p>Analysis</p>
            <h2>AI</h2>
            <p>Classification integration</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("🚀 Get Started")

    st.write(
        "Open News Analysis from the sidebar "
        "to search and retrieve news articles."
    )


# ---------------- NEWS ANALYSIS ----------------
elif page == "📰 News Analysis":

    st.title("📰 Live News Analysis")

    st.write(
        "Search news topics and retrieve current articles."
    )

    query = st.text_input(
        "Enter your news topic",
        placeholder="Example: Karnataka technology news"
    )

    search = st.button(
        "🔍 Fetch and Analyse News",
        use_container_width=True
    )

    if search:

        if not API_KEY:
            st.error(
                "GNews API key missing. Configure GNEWS_API_KEY "
                "in Streamlit Secrets."
            )

        elif not query.strip():
            st.warning("Please enter a news topic.")

        else:

            with st.spinner("Fetching news articles..."):

                try:
                    articles = fetch_news(
                        query.strip(),
                        API_KEY
                    )

                    if articles:

                        st.success(
                            f"Found {len(articles)} news articles."
                        )

                        st.subheader("🗞️ Search Results")

                        for i, article in enumerate(articles):

                            title = article.get(
                                "title", "Untitled"
                            )

                            description = article.get(
                                "description",
                                "No description available."
                            )

                            url = article.get("url", "")

                            source = article.get(
                                "source", {}
                            )

                            source_name = (
                                source.get("name", "Unknown")
                                if isinstance(source, dict)
                                else str(source)
                            )

                            image_url = article.get("image")

                            with st.container():

                                st.markdown(
                                    f'<div class="news-card">'
                                    f'<h3>{i+1}. {title}</h3>'
                                    f'<p>{description}</p>'
                                    f'<p>📰 Source: {source_name}</p>'
                                    f'</div>',
                                    unsafe_allow_html=True
                                )

                                if image_url:
                                    st.image(
                                        image_url,
                                        width=350
                                    )

                                if url.startswith("https://"):
                                    st.link_button(
                                        "Read Full Article ↗",
                                        url
                                    )

                                st.divider()

                    else:
                        st.warning(
                            "No articles found. Try another topic."
                        )

                except Exception as e:
                    st.error(
                        "Unable to fetch news. "
                        "Please check your API connection."
                    )
                    st.caption(str(e))


# ---------------- ABOUT ----------------
elif page == "ℹ️ About":

    st.title("About TruthLens")

    st.write("""
    TruthLens is a Python-based news analysis project.

    The platform is designed to retrieve news articles
    and support the identification of potentially
    misleading information.

    **Technologies used:**

    - Python
    - Streamlit
    - Machine Learning
    - GNews API
    - HTML and CSS
    """)

    st.info(
        "Note: News retrieval is implemented here. "
        "Fake/Real classification requires a trained "
        "machine learning model."
    )


# ---------------- FOOTER ----------------
st.divider()

st.caption(
    "TruthLens | AI-Powered News Intelligence | "
    "College Mini Project"
)
