import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import Pipeline, FeatureUnion
from src.features import PasswordFeatureExtractor, word_to_char_list

DATA_PATH = os.path.join(BASE_DIR, 'data', 'passwords.csv')
MODEL_DIR = os.path.join(BASE_DIR, 'models')
MODEL_PATH = os.path.join(MODEL_DIR, 'advanced_rf_model.pkl')

def train():
    if not os.path.exists(DATA_PATH):
        print("Dataset not found. Run dummy generator first.")
        return

    print("Loading data...")
    df = pd.read_csv(DATA_PATH)
    df.dropna(inplace=True)
    
    X = df['password'].astype(str)
    y = df['strength']
    
    # Advanced AI: Combine NLP (TF-IDF) with Feature Engineering (Entropy/Math Features)
    combined_features = FeatureUnion([
        ('nlp', TfidfVectorizer(tokenizer=word_to_char_list, token_pattern=None)),
        ('heuristics', PasswordFeatureExtractor())
    ])
    
    # Wrap everything in a single easily exportable Pipeline
    pipeline = Pipeline([
        ('features', combined_features),
        ('classifier', RandomForestClassifier(n_estimators=100, random_state=42))
    ])
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Advanced Pipeline (NLP + Heuristics)...")
    pipeline.fit(X_train, y_train)
    
    acc = pipeline.score(X_test, y_test)
    print(f"Model accuracy on test set: {acc * 100:.2f}%")
    
    os.makedirs(MODEL_DIR, exist_ok=True)
    joblib.dump(pipeline, MODEL_PATH)
    print("Advanced model saved successfully!")

if __name__ == '__main__':
    train()
