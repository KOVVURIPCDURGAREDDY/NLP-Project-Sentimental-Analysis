import streamlit as st

st.set_page_config(page_title="Help Center", layout="centered")

st.markdown("""
    <h2 style='color:#1DA1F2'>📘 Help Center</h2>
    <ul>
        <li><b>How do I get my Bearer Token?</b><br/>Visit Twitter Developer Portal → Create App → Copy Bearer Token.</li><br/>
        <li><b>What is Sentiment Analysis?</b><br/>It's the process of identifying the emotional tone behind a series of words.</li><br/>
        <li><b>Why am I getting errors while fetching tweets?</b><br/>Check if your bearer token is valid and you typed the username correctly.</li><br/>
        <li><b>Can I analyze non-English tweets?</b><br/>Currently, this version only supports English text.</li>
    </ul>
""", unsafe_allow_html=True)
