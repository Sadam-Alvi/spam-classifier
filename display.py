import pandas as pd
import streamlit as st
from nltk.corpus import stopwords
import nltk
import re
from nltk.stem import WordNetLemmatizer
from nltk.stem import PorterStemmer
import pickle

# Load trained model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Load trained vectorizer
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


lemmatizer = WordNetLemmatizer()
stemer = PorterStemmer()

email = st.text_input("Enter Your Message Here")
button = st.button("Press to Predict")
def prep(text):
    text = text.lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = text.split()
    stop_words = set(stopwords.words("english"))
    text = [word for word in text if word.lower() not in stop_words]
    lemmatized_words = [lemmatizer.lemmatize(word) for word in text]
    text = stemer.stem(" ".join(text))
    text = vectorizer.transform([text]).toarray()
    return text
if button:
    email = prep(email)
    prediction = model.predict(email)
    if prediction==1:
        st.write("Email is Spam")
    else:
        st.write("Email is not Spam")