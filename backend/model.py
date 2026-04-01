import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
import json
import os

# Download required NLTK data
nltk.download('stopwords')

# Initialize stemmer and stopwords
stemmer = PorterStemmer()
stop_words = set(stopwords.words('english'))

# Path for storing training data
DATA_FILE = os.path.join(os.path.dirname(__file__), 'training_data.json')

# Default training data
DEFAULT_DATA = {
    'real_news': [
        "Scientists discover new treatment for cancer that shows promising results in early trials.",
        "Government announces new economic policy to support small businesses during inflation.",
        "Local sports team wins national championship after decades of effort.",
        "New study from Harvard shows regular exercise improves mental health significantly.",
        "Weather forecast predicts heavy rain and possible flooding in coastal areas next week.",
        "The central bank raised interest rates to combat rising inflation.",
        "Researchers develop a new battery that charges in under 5 minutes.",
        "Public schools will receive additional funding for STEM education programs."
    ],
    'fake_news': [
        "Aliens land in downtown New York City and demand to speak to the mayor.",
        "President announces vacation on Mars starting next month.",
        "Chocolate cures all diseases according to new research from unknown institute.",
        "Local man finds living dinosaur in his backyard after heavy rain.",
        "Scientists prove Earth is flat after all, NASA admits cover-up.",
        "Drinking bleach can prevent coronavirus, says anonymous expert.",
        "Moon is made of green cheese, new telescope confirms.",
        "Time travel is now possible using household microwave, inventor claims."
    ]
}

def load_training_data():
    """Load training data from JSON file"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return DEFAULT_DATA.copy()
    return DEFAULT_DATA.copy()

def save_training_data(data):
    """Save training data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

def add_news(text, label):
    """Add a new news item to training data"""
    data = load_training_data()
    key = 'real_news' if label.upper() == 'REAL' else 'fake_news'
    
    # Check for duplicates
    if text not in data[key]:
        data[key].append(text)
        save_training_data(data)
        return True, f"Added to {key}"
    return False, "Duplicate entry - already exists"

def remove_news(text, label):
    """Remove a news item from training data"""
    data = load_training_data()
    key = 'real_news' if label.upper() == 'REAL' else 'fake_news'
    
    if text in data[key]:
        data[key].remove(text)
        save_training_data(data)
        return True, f"Removed from {key}"
    return False, "Item not found"

def get_training_stats():
    """Get statistics about training data"""
    data = load_training_data()
    return {
        'real_count': len(data['real_news']),
        'fake_count': len(data['fake_news']),
        'total': len(data['real_news']) + len(data['fake_news'])
    }

def get_all_training_data():
    """Get all training data"""
    return load_training_data()

def preprocess_text(text):
    """Clean and preprocess text data"""
    # Convert to lowercase
    text = text.lower()
    # Remove special characters and digits
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Tokenize and remove stopwords
    words = text.split()
    words = [stemmer.stem(word) for word in words if word not in stop_words]
    return ' '.join(words)

def train_model(use_saved_data=True):
    """Train the fake news detection model"""
    if use_saved_data:
        training_data = load_training_data()
        real_news = training_data['real_news']
        fake_news = training_data['fake_news']
    else:
        real_news = DEFAULT_DATA['real_news']
        fake_news = DEFAULT_DATA['fake_news']
    
    # Ensure we have enough data
    if len(real_news) < 2 or len(fake_news) < 2:
        raise ValueError("Need at least 2 examples of each type to train")
    
    data = {
        'text': real_news + fake_news,
        'label': ['REAL'] * len(real_news) + ['FAKE'] * len(fake_news)
    }
    df = pd.DataFrame(data)
    
    # Preprocess text
    df['text'] = df['text'].apply(preprocess_text)
    
    # Split data
    test_size = min(0.2, 1 / len(df))  # Ensure we have at least 1 test sample
    x_train, x_test, y_train, y_test = train_test_split(
        df['text'], df['label'], test_size=test_size, random_state=42
    )
    
    # Initialize TfidfVectorizer
    tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.9)
    
    # Fit and transform train set, transform test set
    tfidf_train = tfidf_vectorizer.fit_transform(x_train)
    tfidf_test = tfidf_vectorizer.transform(x_test)
    
    # Initialize and train PassiveAggressiveClassifier
    pac = PassiveAggressiveClassifier(max_iter=50)
    pac.fit(tfidf_train, y_train)
    
    # Predict on test set
    y_pred = pac.predict(tfidf_test)
    score = accuracy_score(y_test, y_pred)
    print(f'Accuracy: {round(score*100,2)}%')
    
    # Save model and vectorizer
    model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
    vectorizer_path = os.path.join(os.path.dirname(__file__), 'vectorizer.pkl')
    joblib.dump(pac, model_path)
    joblib.dump(tfidf_vectorizer, vectorizer_path)
    
    return pac, tfidf_vectorizer, round(score*100, 2)

def load_model():
    """Load the pre-trained model and vectorizer"""
    try:
        model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')
        vectorizer_path = os.path.join(os.path.dirname(__file__), 'vectorizer.pkl')
        model = joblib.load(model_path)
        vectorizer = joblib.load(vectorizer_path)
        return model, vectorizer
    except FileNotFoundError:
        print("Model not found. Training new model...")
        model, vectorizer, _ = train_model()
        return model, vectorizer

def reload_model():
    """Reload model after retraining"""
    global model, vectorizer
    model, vectorizer = load_model()
    return model, vectorizer

# Load model when module is imported
model, vectorizer = load_model()