from pathlib import Path
import pandas as pd
import streamlit as st
import requests

from api import fetch_news

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
