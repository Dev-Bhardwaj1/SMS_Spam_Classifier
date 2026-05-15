import streamlit as st
import pickle
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

# Page configuration
st.set_page_config(page_title="SMS Spam Detector",
                   page_icon="📩", layout="wide")

# # Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #FF4B4B;
        color: white;
    }
    .result-text {
        font-size: 24px;
        font-weight: bold;
        text-align: center;
    }
    </style>
    """, unsafe_allow_html=True)  # Changed from 'unsafe_allow_all_headers'

# Pre-download NLTK data


@st.cache_resource
def load_nltk():
    nltk.download('punkt')
    nltk.download('punkt_tab')
    nltk.download('stopwords')


load_nltk()
ps = PorterStemmer()


def transform_text(text):
    text = text.lower()
    text = nltk.word_tokenize(text)
    y = [i for i in text if i.isalnum()]
    text = [i for i in y if i not in stopwords.words(
        'english') and i not in string.punctuation]
    return " ".join([ps.stem(i) for i in text])


# Load models safely
try:
    tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
    model = pickle.load(open('model.pkl', 'rb'))
except FileNotFoundError:
    st.error("Model files (vectorizer.pkl or model.pkl) not found. Please ensure they are in the project folder.")

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/clouds/200/000000/spam.png")
    st.title("About")
    st.info("This AI-powered tool classifies SMS messages as 'Spam' or 'Ham' (Not Spam) using Machine Learning.")
    st.markdown("---")
    st.markdown("### How it works:")
    st.write("1. Pre-processes text (Stemming & Stopwords)")
    st.write("2. Vectorizes using TF-IDF")
    st.write("3. Predicts using a trained Model")

# Main UI
st.title('📩 SMS Spam Classifier')
st.markdown("Check if your messages are safe or suspicious in seconds.")

col1, col2 = st.columns([2, 1])

with col1:
    input_sms = st.text_area(
        'Paste your SMS content below:', height=200, placeholder="Type message here...")

    if st.button('Analyze Message'):
        if input_sms.strip():
            # 1. Preprocess
            transformed_sms = transform_text(input_sms)
            # 2. Vectorize
            vectorized_sms = tfidf.transform([transformed_sms])
            # 3. Predict
            result = model.predict(vectorized_sms)[0]

            # 4. Display
            st.markdown("---")
            if result == 1:
                st.error('🚨 This message is classified as **SPAM**')
            else:
                st.success('✅ This message is classified as **HAM** (Safe)')
        else:
            st.warning("Please enter some text to classify.")

with col2:
    st.markdown("### Statistics")
    st.write("Model Accuracy: ~97%")
    st.write("Vectorization: TF-IDF")
    st.write("Classification: MultinomialNB")  # Or whatever model you used
