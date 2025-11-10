import pandas as pd
import re
import nltk
import pickle
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Download stopwords
nltk.download('stopwords')

# ✅ Step 1: Data and Labels
text_data = [
    # Positive
    'I love this product',
    'This is amazing',
    'Absolutely wonderful',
    'I love my country',
    'India is beautiful',
    'What a great day',

    # Negative
    'I hate this item',
    'This is terrible',
    'Worst thing ever',
    'I hate corruption',
    'So frustrating',
    'I am very angry'
]

labels = [1, 1, 1, 1, 1, 1,  0, 0, 0, 0, 0, 0]

data = pd.DataFrame({
    'text': text_data,
    'target': labels
})

# ✅ Step 2: Preprocessing
stemmer = PorterStemmer()
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    text = text.lower().split()
    text = [stemmer.stem(word) for word in text if word not in stop_words]
    return ' '.join(text)

data['text'] = data['text'].apply(preprocess)

# ✅ Step 3: Train/test split
X = data['text']
y = data['target']
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

# ✅ Step 4: TF-IDF vectorization
vectorizer = TfidfVectorizer()
X_train_vec = vectorizer.fit_transform(X_train)
X_test_vec = vectorizer.transform(X_test)

# ✅ Step 5: Train model
model = LogisticRegression()
model.fit(X_train_vec, y_train)

# ✅ Step 6: Evaluate accuracy
y_pred = model.predict(X_test_vec)
acc = accuracy_score(y_test, y_pred)
print(f"✅ Model trained successfully with accuracy: {acc:.2f}")

# ✅ Step 7: Save model and vectorizer
with open('model (10).pkl', 'wb') as mf:
    pickle.dump(model, mf)

with open('vectorizer (1).pkl', 'wb') as vf:
    pickle.dump(vectorizer, vf)

print("✅ model (10).pkl and vectorizer (1).pkl saved successfully.")
