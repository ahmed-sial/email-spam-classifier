"""
import numpy as np
import pandas as pd
import streamlit as st
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import string
import joblib

ps = PorterStemmer()
# Load model
def load_model():
    return joblib.load("email_spam_ham_clf.joblib")

# Transform text 
def transform_text(text):
    t = text.lower()
    t = word_tokenize(t)
    y = []
    for i in t:
        if i.isalnum():
            y.append(i)

    t = y[:]
    y.clear()
    for i in t:
        if i not in stopwords.words("english") and i not in string.punctuation:
            y.append(i)

    t = y[:]
    y.clear()
    for i in t:
        y.append(ps.stem(i))

    return " ".join(y)

model = load_model()

st.title("Email Spam Classifier")

text = st.text_area("Enter your email here")
transformed_text = transform_text(text)

btn = st.button("Predict")

if btn:
    result = model.predict([transformed_text])
    if result.item() == 0:
        st.write("Ham")
    else:
        st.write("Spam")
"""

import numpy as np
import pandas as pd
import streamlit as st
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import string
import joblib
import time

st.set_page_config(
    page_title="Email Spam Classifier",
    page_icon="📧",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
    <style>
        body {
            background: linear-gradient(135deg, #c9d6ff, #e2e2e2);
            font-family: 'Poppins', sans-serif;
        }
        .result-box {
            border-radius: 15px;
            padding: 20px;
            text-align: center;
            font-weight: bold;
            color: white;
            margin-top: 20px;
        }
        .spam {
            background-color: #e74c3c;
        }
        .ham {
            background-color: #27ae60;
        }
        footer {visibility: hidden;}
    </style>
""", unsafe_allow_html=True)

ps = PorterStemmer()

@st.cache_resource
def load_model():
    return joblib.load("email_spam_ham_clf.joblib")

def transform_text(text):
    t = text.lower()
    t = word_tokenize(t)
    y = []
    for i in t:
        if i.isalnum():
            y.append(i)
    t = y[:]
    y.clear()
    for i in t:
        if i not in stopwords.words("english") and i not in string.punctuation:
            y.append(i)
    t = y[:]
    y.clear()
    for i in t:
        y.append(ps.stem(i))
    return " ".join(y)

model = load_model()

st.title("Email Spam Classifier")
st.markdown("<div class='custom-caption'>Detect whether an email is <b>Spam</b> or <b>Ham</b> instantly using NLP and Machine Learning!</div></br>", unsafe_allow_html=True)
text = st.text_area("Enter your email here:", height=200, placeholder="Type or paste an email message...")

if st.button("Predict"):
    if text.strip() == "":
        st.warning("⚠️ Please enter some text before predicting.")
    else:
        with st.spinner("🔍 Analyzing your email..."):
            time.sleep(1.5)
            transformed_text = transform_text(text)
            result = model.predict([transformed_text])

        if result.item() == 0:
            st.markdown("<div class='result-box ham'>This email seems Safe (Ham)</div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='result-box spam'>This email seems Suspicious (Spam)</div>", unsafe_allow_html=True)
