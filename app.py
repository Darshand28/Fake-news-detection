from pathlib import Path
import pandas as pd
import streamlit as st
import requests

from api import fetch_news
st.title("Fake News Dectection")
st.header("Live News Analysis")
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# PAGE CONFIG MUST COME FIRST
st.set_page_config(
    page_title="TruthLens | Fake News Detection",
    page_icon="📰",
    layout="wide"
)
