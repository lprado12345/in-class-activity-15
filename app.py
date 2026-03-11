import streamlit as st
import requests
from bs4 import BeautifulSoup

st.title("URL Content Extractor")

url = st.text_input("Paste a URL:")

if st.button("Extract Content"):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(separator=" ", strip=True)

        cleaned_text = " ".join(text.split())
        preview = cleaned_text[:200]
        word_count = len(cleaned_text.split())

        st.subheader("Preview")
        st.write(preview)

        st.subheader("Word Count")
        st.write(word_count)

    except Exception as e:
        st.error(f"Failed to fetch content: {e}")