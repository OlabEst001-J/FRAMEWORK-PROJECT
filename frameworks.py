# cord19_streamlit_app.py
import os
import requests
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud
import streamlit as st

# -------- SETTINGS --------
DATA_URL = "https://raw.githubusercontent.com/allenai/cord19/main/metadata.csv"  # Replace with correct URL if needed
LOCAL_FILE = "metadata.csv"

st.title("CORD-19 Metadata Analysis")

# -------- DOWNLOAD CSV --------
def download_file(url, local_filename):
    """Download a file from a URL if it does not exist locally."""
    if not os.path.exists(local_filename):
        st.info("Downloading metadata.csv… Please wait.")
        response = requests.get(url, stream=True)
        response.raise_for_status()  # raise error if bad status
        with open(local_filename, 'wb') as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
        st.success(f"Downloaded {local_filename}")
    return local_filename

try:
    file_path = download_file(DATA_URL, LOCAL_FILE)
    df = pd.read_csv(file_path)

    st.subheader("First 5 Rows of the Dataset")
    st.write(df.head())

    st.subheader("Dataset Info")
    st.write(f"Rows: {df.shape[0]}, Columns: {df.shape[1]}")

    # -------- TOP JOURNALS --------
    st.subheader("Top Journals")
    if 'journal' in df.columns:
        top_journals = df['journal'].value_counts().head(10)
        st.bar_chart(top_journals)
    else:
        st.warning("Column 'journal' not found in dataset.")

    # -------- WORDCLOUD --------
    st.subheader("WordCloud of Titles")
    if 'title' in df.columns:
        text = " ".join(str(t) for t in df['title'].dropna())
        wc = WordCloud(width=800, height=400, background_color="white").generate(text)
        fig, ax = plt.subplots()
        ax.imshow(wc, interpolation="bilinear")
        ax.axis("off")
        st.pyplot(fig)
    else:
        st.warning("Column 'title' not found in dataset.")

except requests.exceptions.RequestException as e:
    st.error(f"Error downloading file: {e}")
except Exception as e:
    st.error(f"An error occurred: {e}")
