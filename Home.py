import streamlit as st

st.set_page_config(page_title="Home | Twitter Sentiment App", layout="centered")

st.markdown("""
    <h1 style='text-align: center; color: #1DA1F2;'>🐦 Twitter Sentiment Analysis</h1>
    <p style='text-align: center; font-size: 18px;'>Analyze the sentiment of tweets using Machine Learning</p>
""", unsafe_allow_html=True)

st.image("https://i.imgur.com/9R6G9xn.png", use_column_width=True)

st.markdown("""
    ### 🔍 Features:
    - Analyze any text sentiment
    - Fetch tweets by Twitter username
    - Uses ML model trained on Twitter data
    - Simple, fast, and interactive interface

    Navigate to the sidebar 👉 to start analyzing tweets!
""")
