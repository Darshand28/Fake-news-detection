
# ---------- PROFESSIONAL OUTPUT PAGE ----------

if analyze:

    if len(news_text.strip()) < 20:
        st.warning("Please enter at least 20 characters.")

    else:

        with st.spinner("Analysing news using AI..."):

            features = vectorizer.transform([news_text])
            prediction = model.predict(features)[0]
            scores = model.predict_proba(features)[0]

        fake_score = float(
            scores[list(model.classes_).index("fake")]
        ) * 100

        real_score = float(
            scores[list(model.classes_).index("real")]
        ) * 100

        st.divider()

        st.title("📊 News Analysis Report")

        # Prediction result
        if prediction == "fake":

            st.error("🚨 FAKE-LIKE TEXT PATTERN")

            result_name = "FAKE-LIKE"

        else:

            st.success("✅ REAL-LIKE TEXT PATTERN")

            result_name = "REAL-LIKE"

        st.caption(
            "This is a text classification result, "
            "not verification of the news claim."
        )

        # Statistics
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Text Characters",
                len(news_text)
            )

        with col2:
            st.metric(
                "Word Count",
                len(news_text.split())
            )

        with col3:
            st.metric(
                "Highest Model Score",
                f"{max(fake_score, real_score):.2f}%"
            )

        st.divider()

        # Classification chart
        st.subheader("📈 Classification Scores")

        score_data = pd.DataFrame({
            "Category": ["Fake-like", "Real-like"],
            "Score": [fake_score, real_score]
        })

        st.bar_chart(
            score_data.set_index("Category")
        )

        # Detailed scores
        col1, col2 = st.columns(2)

        with col1:
            st.metric("Fake-like score", f"{fake_score:.2f}%")

        with col2:
            st.metric("Real-like score", f"{real_score:.2f}%")

        # Download report
        report = f"""
TRUTHLENS AI - NEWS ANALYSIS REPORT

Prediction: {result_name}

Fake-like score: {fake_score:.2f}%
Real-like score: {real_score:.2f}%

Character count: {len(news_text)}
Word count: {len(news_text.split())}

Submitted News:
{news_text}

Note:
This is an educational machine learning
classification result, not factual verification.
"""

        st.download_button(
            label="📥 Download Analysis Report",
            data=report,
            file_name="truthlens_analysis.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.info(
            "Always verify important news using "
            "reliable news sources."
        )
