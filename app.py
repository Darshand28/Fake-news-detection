
import streamlit as st
import pandas as pd
from datetime import datetime
from api import fetch_news

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="TruthLens Dashboard",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# 2. SESSION STATE
# ==========================================

if "search_history" not in st.session_state:
    st.session_state.search_history = []

if "total_articles" not in st.session_state:
    st.session_state.total_articles = 0

if "latest_articles" not in st.session_state:
    st.session_state.latest_articles = []

if "total_searches" not in st.session_state:
    st.session_state.total_searches = 0

# ==========================================
# 3. CUSTOM CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0b1120;
    color: #f8fafc;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #111c30;
}

[data-testid="stMetric"] {
    background-color: #172338;
    border: 1px solid #293b58;
    padding: 20px;
    border-radius: 14px;
}

[data-testid="stMetricLabel"] {
    color: #cbd5e1;
}

[data-testid="stMetricValue"] {
    color: #60a5fa;
}

.hero {
    background: linear-gradient(120deg, #172554, #1e40af);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 36px;
}

.hero p {
    color: #dbeafe;
    font-size: 16px;
}

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 9px;
    border: none;
    min-height: 42px;
}

.stButton button:hover {
    background-color: #1d4ed8;
    color: white;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 4. API CONFIGURATION
# ==========================================

try:
    API_KEY = st.secrets.get("GNEWS_API_KEY", "")
except Exception:
    API_KEY = ""


# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("🔍 TruthLens")

    st.caption("AI News Intelligence Platform")

    st.divider()

    page = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "News Analysis",
            "Search History",
            "About Project"
        ]
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    if API_KEY:
        st.success("API Configuration Available")
    else:
        st.warning("API Key Not Configured")

    st.caption("Version 2.0")


# ==========================================
# 6. DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <h1>🔍 TruthLens Dashboard</h1>
        <p>Welcome to your intelligent news monitoring platform.</p>
        <p>Search, retrieve and explore news articles in one place.</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("📊 Platform Overview")

    # Calculate actual statistics

    total_searches = st.session_state.total_searches

    total_articles = st.session_state.total_articles

    unique_topics = len(set(
        item["topic"]
        for item in st.session_state.search_history
    ))

    # Metric cards

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Searches",
            total_searches,
            help="Number of successful news search requests."
        )

    with col2:
        st.metric(
            "Articles Retrieved",
            total_articles
        )

    with col3:
        st.metric(
            "Unique Topics",
            unique_topics
        )

    st.divider()

    # Activity chart

    st.subheader("📈 News Search Activity")

    if st.session_state.search_history:

        history_df = pd.DataFrame(
            st.session_state.search_history
        )

        chart_df = (
            history_df.groupby("topic")
            .size()
            .reset_index(name="Search Count")
            .sort_values("Search Count", ascending=False)
        )

        st.bar_chart(
            chart_df.set_index("topic"),
            y="Search Count",
            use_container_width=True
        )

    else:

        st.info(
            "No search activity yet. "
            "Go to News Analysis and search for a topic."
        )

    st.divider()

    # Recent activity

    st.subheader("🕒 Recent Search Activity")

    if st.session_state.search_history:

        recent = st.session_state.search_history[-5:]

        for item in reversed(recent):

            with st.container(border=True):

                c1, c2 = st.columns([3, 1])

                with c1:
                    st.write("🔎 " + item["topic"])

                with c2:
                    st.caption(item["time"])

                st.caption(
                    str(item["articles"]) + " articles retrieved"
                )

    else:
        st.info("Your recent searches will appear here.")

    st.divider()

    # Latest news

    st.subheader("📰 Latest Retrieved News")

    if st.session_state.latest_articles:

        for article in st.session_state.latest_articles[:3]:

            with st.container(border=True):

                st.markdown(
                    "**" + article.get("title", "Untitled") + "**"
                )

                st.write(
                    article.get(
                        "description",
                        "No description available."
                    )
                )

                url = article.get("url", "")

                if url.startswith("https://"):
                    st.link_button(
                        "Read Article ↗",
                        url
                    )

    else:

        st.info(
            "No news articles retrieved yet."
        )


# ==========================================
# 7. NEWS ANALYSIS PAGE
# ==========================================

elif page == "News Analysis":

    st.title("📰 Live News Analysis")

    st.write(
        "Search for news topics and retrieve articles."
    )

    query = st.text_input(
        "Enter News Topic",
        placeholder="Example: Karnataka technology news"
    )

    if st.button(
        "🔍 Fetch and Analyse News",
        use_container_width=True
    ):

        if not API_KEY:

            st.error(
                "GNews API key is missing. "
                "Configure GNEWS_API_KEY in Streamlit Secrets."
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

                        count = len(articles)

                        st.session_state.total_searches += 1

                        st.session_state.total_articles += count

                        st.session_state.search_history.append({
                            "topic": query.strip(),
                            "articles": count,
                            "time": datetime.now().strftime(
                                "%d-%m-%Y %H:%M"
                            )
                        })

                        st.session_state.latest_articles = articles

                        st.success(
                            f"Successfully retrieved {count} articles!"
                        )

                        for index, article in enumerate(articles):

                            with st.container(border=True):

                                st.subheader(
                                    f"{index + 1}. "
                                    + article.get("title", "Untitled")
                                )

                                description = article.get(
                                    "description",
                                    "No description available."
                                )

                                st.write(description)

                                image_url = article.get("image")

                                if image_url and image_url.startswith("https://"):
                                    st.image(
                                        image_url,
                                        width=350
                                    )

                                source = article.get("source", {})

                                if isinstance(source, dict):
                                    st.caption(
                                        "Source: "
                                        + source.get("name", "Unknown")
                                    )

                                url = article.get("url", "")

                                if url.startswith("https://"):
                                    st.link_button(
                                        "Read Full Article ↗",
                                        url
                                    )

                    else:

                        st.warning(
                            "No articles found. Try another topic."
                        )

                except Exception as error:

                    st.error(
                        "Unable to retrieve news. "
                        "Please check your API configuration."
                    )

                    st.caption(str(error))


# ==========================================
# 8. SEARCH HISTORY PAGE
# ==========================================

elif page == "Search History":

    st.title("📚 Search History")

    st.write(
        "Review your previous news searches."
    )

    if st.session_state.search_history:

        history_df = pd.DataFrame(
            st.session_state.search_history
        )

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = history_df.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download Search History",
            data=csv_data,
            file_name="truthlens_history.csv",
            mime="text/csv"
        )

        if st.button("Clear Search History"):

            st.session_state.search_history = []

            st.session_state.total_searches = 0

            st.session_state.total_articles = 0

            st.session_state.latest_articles = []

            st.rerun()

    else:

        st.info("No search history available.")


# ==========================================
# 9. ABOUT PROJECT PAGE
# ==========================================

elif page == "About Project":

    st.title("ℹ️ About TruthLens")

    st.markdown("""
    ### Project Description

    TruthLens is a Python-based news analysis platform
    developed as a Computer Science Engineering mini project.

    ### Main Technologies

    - Python
    - Streamlit
    - GNews API
    - Pandas
    - Machine Learning (planned integration)

    ### Main Modules

    1. News Retrieval
    2. Dashboard Analytics
    3. Search History
    4. News Classification (next development stage)

    ### Project Objective

    To provide a platform for retrieving news articles
    and supporting the identification of misleading information.
    """)

    st.info(
        "Current version retrieves news and tracks searches. "
        "Fake/Real classification needs a trained ML model."
    )


# ==========================================
# 10. FOOTER
# ==========================================

st.divider()

st.caption(
    "TruthLens | AI-Powered News Intelligence | "
    "College Mini Project | Version 2.0"
)
