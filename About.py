import streamlit as st

st.set_page_config(page_title="About Us", layout="centered")

st.markdown("""
    <h2 style='color:#1DA1F2'>About This Project</h2>
    <p>This is a simple sentiment analysis web app built using:</p>
    <ul>
        <li>Python</li>
        <li>Streamlit</li>
        <li>Machine Learning (Logistic Regression)</li>
        <li>Twitter API (v2)</li>
    </ul>
    <br/>
    <p>Developed by: <b> P C Durga Reddy Kovvuri </b><br/>
    Contact: <i>your_email@example.com</i>
    </p>
""", unsafe_allow_html=True)
