st.header("Live News Analysis")

api_key = st.secrets.get("GNEWS_API_KEY", "24472d4baba644f5b5f8817e987f5398")

if not api_key:
    st.warning("Please configure your GNews API key in Streamlit Secrets.")
else:
    query = st.text_input(
        "Search news",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("Fetch and Analyse News"):
        if not query.strip():
            st.warning("Enter a topic to search.")
        else:
            try:
                articles = fetch_news(query, api_key)

                if not articles:
                    st.info("No news articles found.")
                else:
                    results = []

                    for article in articles:
                        title = article.get("title", "")
                        description = article.get("description", "")
                        content = article.get("content", "")

                        news_text = " ".join(
                            [title, description, content]
                        ).strip()

                        if not news_text:
                            continue

                        transformed = vectorizer.transform(
                            [news_text]
                        )

                        prediction = model.predict(transformed)[0]

                        probabilities = model.predict_proba(
                            transformed
                        )[0]

                        confidence = max(probabilities) * 100

                        results.append({
                            "Title": title,
                            "Source": article.get(
                                "source", {}
                            ).get("name", "Unknown"),
                            "Prediction": str(prediction).upper(),
                            "Model Score (%)": round(confidence, 2),
                            "Published": article.get(
                                "publishedAt", ""
                            ),
                            "URL": article.get("url", "")
                        })

                    st.dataframe(
                        pd.DataFrame(results),
                        use_container_width=True
                    )

                    st.download_button(
                        "Download Analysis Report",
                        pd.DataFrame(results).to_csv(
                            index=False
                        ),
                        "news_analysis_report.csv",
                        "text/csv"
                    )

            except requests.RequestException as error:
                st.error(f"News API error: {error}")
