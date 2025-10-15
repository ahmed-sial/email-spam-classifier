# 📧 Email Spam Classifier

An intelligent Email Spam Detection System built using Machine Learning and Natural Language Processing (NLP). This project aims to automatically classify emails as **Spam** or **Ham** (Not Spam) using advanced text processing and ensemble learning methods.

---

## 🚀 Project Overview

Spam emails remain a major cybersecurity concern, cluttering inboxes and often serving as a vector for phishing attacks. This project tackles that challenge using a data-driven machine learning approach.

A dataset of **40,000+ real-world email messages** was used to train and evaluate multiple models. After extensive experimentation, the **ExtraTreesClassifier** (Ensemble Model) delivered the most accurate and stable results.

---

## 🧠 Key Features

- **📂 Dataset**: 40,000+ labeled emails (spam/ham)

- **🧩 Preprocessing Pipeline**:
  - Text normalization (lowercasing)
  - Tokenization
  - Stopword removal (NLTK)
  - Stemming using PorterStemmer
  - TF-IDF vectorization for feature extraction

- **🤖 Models Tried**:
  - Naive Bayes variants (Multinomial, Bernoulli, Gaussian)
  - Logistic Regression
  - SVM (Linear and RBF)
  - Decision Tree
  - Random Forest
  - K-Nearest Neighbors
  - AdaBoost
  - Gradient Boosting
  - Bagging
  - XGBoost
  - LightGBM
  - CatBoost
  - **ExtraTreesClassifier** ✅ (Selected)

- **🏆 Best Model**: ExtraTreesClassifier — robust ensemble model providing excellent generalization and performance stability

- **⚙️ Vectorizer**: TF-IDF (Term Frequency–Inverse Document Frequency)

- **🌐 Frontend**: Interactive web interface built with Streamlit, featuring a modern and animated UI for user input and predictions

---

## 📊 Model Training Summary

| Step | Description |
|------|-------------|
| **Data Cleaning** | Removed duplicates, null values, and irrelevant symbols |
| **Text Preprocessing** | Tokenization, stopword removal, stemming |
| **Feature Extraction** | TF-IDF Vectorizer with 10,000+ features |
| **Model Evaluation** | 13 different models evaluated on Accuracy, F1, Recall, Precision |
| **Best Model** | ExtraTreesClassifier (Highest accuracy and stability) |

---

## ⚔️ Challenges Faced

- **⚙️ Resource Limitations**: Handling and vectorizing 40,000+ emails required significant RAM and CPU time
- **🧮 High-Dimensional Data**: TF-IDF produced large sparse matrices, demanding careful optimization
- **📉 Overfitting Risks**: Some models performed well on training data but poorly generalized — resolved using ensemble methods
- **⏳ Slow Training**: Training multiple complex models took hours without GPU acceleration
- **🧹 Text Noise**: Emails contained HTML, URLs, and special characters that needed thorough cleaning

---

## 🧪 Results

**Final Model**: ExtraTreesClassifier

- **Accuracy**: ~98%
- **Precision/Recall**: Balanced for both Spam and Ham
- **Speed**: Excellent inference performance after TF-IDF vectorization

---

## 🧰 Tech Stack

| Category | Tools / Libraries |
|----------|-------------------|
| **Programming Language** | Python |
| **ML & NLP** | scikit-learn, NLTK |
| **Vectorization** | TF-IDF |
| **Model Persistence** | joblib |
| **Frontend** | Streamlit |
| **Visualization** | Matplotlib, Seaborn (during experimentation) |

---

## 💻 Usage

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/email-spam-classifier.git
cd email-spam-classifier
```

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
The first time you run your app, make sure to download stopwords and tokenizers:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
```

### 3️⃣ Run the Web App
```bash
streamlit run app.py
```

### 4️⃣ Predict
- Type or paste any email text in the web interface
- Click **"Predict"** to instantly see whether the email is **Spam** or **Ham**

---

## 🧩 Project Structure

```
📁 email-spam-classifier/
├── app.py                     # Streamlit frontend
├── email_spam_ham_clf.joblib  # Trained model file
├── requirements.txt
└── README.md                      # Email dataset (not public)
```

---

## 🧠 Learnings

- Mastered text preprocessing and feature extraction for NLP tasks
- Understood the power of ensemble learning (ExtraTrees)
- Gained experience in evaluating multiple ML models efficiently
- Deployed a fully functional interactive ML web app using Streamlit
- Overcame real-world limitations of large dataset processing and model optimization

---

**Happy Spam Hunting! 🎯**