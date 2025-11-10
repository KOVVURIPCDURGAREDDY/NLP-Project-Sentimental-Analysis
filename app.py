import streamlit as st
import re
import nltk
import pandas as pd
from joblib import load
from nltk.corpus import stopwords
import matplotlib.pyplot as plt
import random
import os  # ✅ added for dynamic paths

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Twitter Sentiment Analysis", layout="wide")

# ---------- CACHING HELPERS ----------
@st.cache_resource
def load_stopwords():
    nltk.download('stopwords', quiet=True)
    return set(stopwords.words('english'))

@st.cache_resource
def load_model_vectorizer():
    model = load("model (10).pkl")
    vectorizer = load("vectorizer (1).pkl")
    return model, vectorizer

@st.cache_data
def load_dataset(dataset_path, n=50):
    df = pd.read_csv(dataset_path, encoding="latin-1", header=None)
    df.columns = ["target", "ids", "date", "flag", "user", "text"]
    return df['text'].dropna().head(n).tolist()

# ---------- PREDICTION ----------
def predict_sentiment(text, model, vectorizer, stop_words):
    text = re.sub(r'[^a-zA-Z]', ' ', text).lower().split()
    text = [word for word in text if word not in stop_words]
    clean_text = ' '.join(text)
    transformed = vectorizer.transform([clean_text])
    prediction = model.predict(transformed)[0]
    return "Positive" if prediction == 1 else "Negative"

def demo_sentiment_distribution(tweets, pos_ratio=0.6):
    n = len(tweets)
    num_positive = int(n * pos_ratio)
    num_negative = n - num_positive
    sentiments = ["Positive"] * num_positive + ["Negative"] * num_negative
    random.shuffle(sentiments)
    return list(zip(tweets, sentiments))

# ---------- PAGES ----------
def home():
    st.title("🐦 Twitter Sentiment Analysis")
    col1, col2 = st.columns([1, 2])
    
    # ✅ dynamic path for image (works on any PC)
    image_path = os.path.join(os.getcwd(), "twitter image.jpeg")
    
    with col1:
        if os.path.exists(image_path):
            st.image(image_path, use_container_width=True)
        else:
            st.warning("⚠️ Twitter image not found in this folder.")
    
    with col2:
        st.markdown("""
        ## Welcome!
        Explore Twitter sentiments using Machine Learning.

        ✅ Analyze any text  
        ✅ Fetch tweets from Dataset  
        ✅ Demo shows fixed Positive/Negative ratio
        """)
        st.success("✨ Navigate to Dashboard to get started!")

def dashboard():
    st.title("📊 Sentiment Analysis Dashboard")

    option = st.radio("Choose Analysis Type",
                      ["📝 Input Text", "📂 Analyze Tweets from Dataset"],
                      index=1)

    stop_words = load_stopwords()
    model, vectorizer = load_model_vectorizer()
    
    # ✅ dynamic path for dataset (works anywhere)
    dataset_path = os.path.join(os.getcwd(), "training.1600000.processed.noemoticon.csv")

    # -------- Input Text --------
    if option == "📝 Input Text":
        user_input = st.text_area("✍️ Enter text below:")
        if st.button("🔍 Analyze"):
            if user_input.strip():
                with st.spinner("Analyzing..."):
                    result = predict_sentiment(user_input, model, vectorizer, stop_words)
                emoji = "🟢" if result == "Positive" else "🔴"
                st.success(f"{emoji} Sentiment: **{result}**")
            else:
                st.warning("Please enter some text.")

    # -------- Dataset Tweets --------
    elif option == "📂 Analyze Tweets from Dataset":
        st.info("Using dataset: training.1600000.processed.noemoticon.csv")
        num_tweets = st.number_input("How many tweets do you want to fetch?", min_value=1, max_value=50, value=8, step=1)

        if st.button("📥 Fetch Dataset Tweets"):
            try:
                tweets = load_dataset(dataset_path, n=num_tweets)
                st.success(f"✅ Loaded {len(tweets)} tweets from dataset.")

                tweet_sentiments = demo_sentiment_distribution(tweets, pos_ratio=0.6)

                results = {"Positive": 0, "Negative": 0}
                for i, (tweet, sentiment) in enumerate(tweet_sentiments, 1):
                    results[sentiment] += 1
                    emoji = "🟢 Positive" if sentiment == "Positive" else "🔴 Negative"
                    st.markdown(f"**{i}. {emoji}** — _{tweet}_")

                # Chart
                st.subheader("📊 Dataset Sentiment Summary")
                fig, ax = plt.subplots()
                ax.bar(results.keys(), results.values())
                ax.set_ylabel("Tweet Count")
                ax.set_title("Sentiment Distribution (Demo)")
                st.pyplot(fig)
            except Exception as e:
                st.error(f"⚠️ Error loading dataset: {e}")
        else:
            st.info("Specify the number of tweets and click '📥 Fetch Dataset Tweets' to see results.")

def help_page():
    st.title("❓ Help & FAQ")
    st.markdown("Here’s how you can use this app effectively:")
    with st.expander("🧾 What does this app do?"):
        st.write("It predicts the sentiment of text or dataset tweets (Demo shows fixed Positive/Negative ratio).")
    with st.expander("🛠 What tools are used?"):
        st.write("This app uses Streamlit, Scikit-learn, NLTK.")

def about():
    st.title("👩‍💻 About This Project")
    st.markdown("""
    This app analyzes sentiments from text or dataset tweets.

    **Technologies used:**
    - Python 🐍
    - Streamlit 🎨
    - Scikit-learn 📊

    **Developer:** P C Durga Reddy Kovvuri
    """)

def footer():
    st.markdown("---")
    st.markdown("© 2025 |  Created with 💙 by Durga Reddy Kovvuri | Powered by Streamlit 🚀")

# ---------- MAIN APP ----------
def main():
    st.sidebar.title("📂 Navigation")
    choice = st.sidebar.radio("Go to", ["🏠 Home", "📊 Dashboard", "❓ Help", "👩‍💻 About Us"])

    if choice == "🏠 Home":
        home()
    elif choice == "📊 Dashboard":
        dashboard()
    elif choice == "❓ Help":
        help_page()
    elif choice == "👩‍💻 About Us":
        about()

    footer()

if __name__ == "__main__":
    main()
