# ---------------- GNEWS API FUNCTION ----------------

def fetch_news(query, api_key):

    url = "https://gnews.io/api/v4/search"

    params = {
        "q": query,
        "lang": "en",
        "country": "in",
        "max": 10,
        "apikey": api_key
    }

    response = requests.get(
        url,
        params=params,
        timeout=15
    )

    response.raise_for_status()

    return response.json().get("articles", [])
# ---------------- LIVE NEWS ANALYSIS ----------------

st.divider()

st.subheader("🌐 Live News Analysis")

api_key = st.secrets.get("GNEWS_API_KEY", "")

if not api_key:

    st.warning("Configure your GNews API key in Streamlit Secrets.")

else:

    search_query = st.text_input(
        "Enter news topic",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("🌐 Fetch and Analyse Live News"):

        if not search_query.strip():

            st.warning("Please enter a news topic.")

        else:

            try:

                with st.spinner("Fetching news articles..."):

                    articles = fetch_news(
                        search_query,
                        api_key
                    )

                if not articles:

                    st.info("No news articles found.")

                else:

                    live_results = []

                    for article in articles:

                        title = article.get("title", "")
                        description = article.get("description", "")
                        content = article.get("content", "")

                        news_content = " ".join([
                            title,
                            description,
                            content
                        ]).strip()

                        if len(news_content) < 20:
                            continue

                        features = vectorizer.transform(
                            [news_content]
                        )

                        prediction = model.predict(features)[0]

                        scores = model.predict_proba(features)[0]

                        confidence = max(scores) * 100

                        live_results.append({
                            "Title": title,
                            "Source": article.get(
                                "source", {}
                            ).get("name", "Unknown"),
                            "Prediction": prediction.upper(),
                            "Model Score": round(confidence, 2),
                            "Published": article.get(
                                "publishedAt", ""
                            ),
                            "URL": article.get("url", "")
                        })

                    if live_results:

                        result_df = pd.DataFrame(live_results)

                        st.success(
                            f"Analysed {len(result_df)} articles."
                        )

                        st.dataframe(
                            result_df,
                            use_container_width=True
                        )

                        st.download_button(
                            "⬇️ Download Live News Report",
                            data=result_df.to_csv(index=False),
                            file_name="truthlens_live_news.csv",
                            mime="text/csv"
                        )

                    else:

                        st.info(
                            "Articles were returned, but did not "
                            "contain enough text for analysis."
                        )

            except requests.RequestException as error:

                st.error(f"News API error: {error}")
