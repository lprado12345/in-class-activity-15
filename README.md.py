# URL Content Extractor

This is a minimal Streamlit application that allows a user to paste a URL, fetch the page content, and display:

- the first 200 characters of the raw text
- the total word count

If the URL cannot be fetched, the app shows an error message using Streamlit.

## How to Run

1. Install the required libraries:

```bash
pip install streamlit requests beautifulsoup4