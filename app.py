from pathlib import Path
import pandas as pd
import streamlit as st
import requests

from API key import fetch_news

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# PAGE CONFIG MUST COME FIRST
st.set_page_config(
    page_title="TruthLens | Fake News Detection",
    page_icon="📰",
    layout="wide"
)
