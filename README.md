# 📩 SMS Spam Classifier

An AI-powered SMS Spam Detection Web App built using **Machine Learning**, **Natural Language Processing (NLP)**, and **Streamlit**.

This application classifies SMS messages as:

- ✅ **Ham (Safe Message)**
- 🚨 **Spam Message**

using **TF-IDF Vectorization** and a trained **Multinomial Naive Bayes** model.

---

# 🚀 Features

- Real-time SMS Spam Detection
- Interactive Streamlit UI
- NLP-based Text Processing
- TF-IDF Vectorization
- Machine Learning Classification
- High Accuracy Prediction
- Responsive and User-Friendly Design

---

# 🧠 Tech Stack

- **Python**
- **Streamlit**
- **Scikit-learn**
- **NLTK**
- **Pickle**

---

# 📂 Project Structure

```bash
SMS-Spam-Classifier/
│
├── app.py
├── model.pkl
├── vectorizer.pkl
├── requirements.txt
├── README.md
└── spam.csv
```

---

# ⚙️ Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/SMS-Spam-Classifier.git
```

---

## Navigate to Project Directory

```bash
cd SMS-Spam-Classifier
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

Application will run on:

```bash
http://localhost:8501
```

---

# 📦 Requirements

```txt
streamlit
scikit-learn
nltk
pandas
numpy
```

---

# 🧹 NLP Preprocessing

The application performs:

- Text Lowercasing
- Tokenization
- Removing Punctuation
- Stopword Removal
- Stemming

### Example

```text
Input:
"Congratulations! You won FREE tickets!!!"

Processed:
"congratul won free ticket"
```

---

# 🤖 Machine Learning Model

| Component | Algorithm |
|----------|-----------|
| Vectorizer | TF-IDF |
| Classifier | Multinomial Naive Bayes |

---

# 📊 Model Accuracy

| Model | Accuracy |
|------|------|
| MultinomialNB | ~97% |

---

# 🌐 Deployment

This project can be deployed on:

- Streamlit Cloud
- Render
- Railway
- Heroku

---

# 📚 Dataset

Dataset Used:
- SMS Spam Collection Dataset

Available on:
- Kaggle
- UCI Machine Learning Repository

---

# 🛠️ Future Improvements

- Deep Learning Integration
- Email Spam Detection
- Multi-language Support
- Spam Probability Score
- Dark Mode

---

## 🚀 Live Demo
https://sms-spam-classifier-2m5x.onrender.com/

---

# 👨‍💻 Author

## Dev Bhardwaj

---

# ⭐ Support

If you like this project, give it a ⭐ on GitHub.

---

