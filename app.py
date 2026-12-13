
import streamlit as st
from api import fetch_news

st.set_page_config(
    page_title="Fake News Detection",
    page_icon="📰"
)

st.title("Fake News Detection")
st.header("Live News Analysis")

api_key = st.secrets.get("GNEWS_API_KEY", "")

query = st.text_input(
    "Search news",
    placeholder="Enter news topic"
)

if st.button("Fetch and Analyse News"):

    if not api_key:
        st.error("GNews API key is missing.")

    elif query.strip():

        articles = fetch_news(query, api_key)

        if articles:
            for article in articles:
                st.subheader(article.get("title", "No title"))

                st.write(
                    article.get("description", "")
                )

                st.write(
                    article.get("url", "")
                )

                st.divider()

        else:
            st.warning("No news articles found.")

    else:
        st.warning("Please enter a news topic.")
