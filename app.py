
import streamlit as st
import pickle

st.title("Fake News Detection System")

model = pickle.load(
    open("model/fake_news_model.pkl", "rb")
)

vectorizer = pickle.load(
    open("model/tfidf_vectorizer.pkl", "rb")
)

news = st.text_area("Enter News Article")

if st.button("Predict News"):

    if news.strip():

        data = vectorizer.transform([news])

        result = model.predict(data)[0]

        if result == "fake":
            st.error("Fake-like News")
        else:
            st.success("Real-like News")

    else:
        st.warning("Please enter news text.")
