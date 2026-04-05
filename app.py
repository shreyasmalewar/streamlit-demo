import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="HTML Deployment Demo", layout="wide")

st.title("Deploying a Website using Streamlit")

# Read HTML file
with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Render HTML
components.html(html_content, height=600, scrolling=True)