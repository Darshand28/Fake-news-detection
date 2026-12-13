# ---------------- LIVE NEWS ANALYSIS ----------------

st.divider()
st.header("🌐 Live News Analysis")

api_key = st.secrets.get("24472d4baba644f5b5f8817e987f5398", "")

if not api_key:

    st.warning("Please configure your GNews API key.")

else:

    query = st.text_input(
        "Search News Topic",
        placeholder="Example: Artificial Intelligence"
    )

    if st.button("Fetch and Analyse News"):

        if query.strip():

            try:
                articles = fetch_news(query, api_key)

                if not articles:
                    st.info("No articles found.")

                for article in articles:

                    title = article.get("title", "")
                    description = article.get("description", "")
                    content = article.get("content", "")

                    news_text = " ".join([
                        title, description, content
                    ]).strip()

                    if len(news_text) < 20:
                        continue

                    features = vectorizer.transform([news_text])

                    prediction = model.predict(features)[0]

                    scores = model.predict_proba(features)[0]

                    confidence = max(scores) * 100

                    st.subheader(title)

                    st.write(
                        "Source:",
                        article.get("source", {}).get("name", "Unknown")
                    )

                    st.write("Prediction:", prediction.upper())

                    st.write(
                        f"Model classification score: {confidence:.2f}%"
                    )

                    st.progress(float(confidence / 100))

                    st.markdown(
                        f"[Read Original Article]({article.get('url', '')})"
                    )

                    st.divider()

            except Exception as error:
                st.error(str(error))

        else:
            st.warning("Enter a news topic.")
