import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

import joblib
import hashlib
import requests

from src.features import PasswordFeatureExtractor, word_to_char_list, calculate_crack_time

MODEL_DIR = os.path.join(BASE_DIR, 'models')
MODEL_PATH = os.path.join(MODEL_DIR, 'advanced_rf_model.pkl')

class AdvancedPasswordAI:
    def __init__(self):
        self.pipeline = None
        self.load_model()
        
    def load_model(self):
        if os.path.exists(MODEL_PATH):
            self.pipeline = joblib.load(MODEL_PATH)
        else:
            print(f"Model not found at {MODEL_PATH}. Train it first.")
            
    def check_hibp(self, password):
        """Cross-references the password against known data breaches via HIBP."""
        sha1_pwd = hashlib.sha1(password.encode('utf-8')).hexdigest().upper()
        prefix, suffix = sha1_pwd[:5], sha1_pwd[5:]
        url = f"https://api.pwnedpasswords.com/range/{prefix}"
        try:
            response = requests.get(url, timeout=3)
            if response.status_code == 200:
                hashes = (line.split(':') for line in response.text.splitlines())
                for h, count in hashes:
                    if h == suffix:
                        return int(count)
        except Exception as e:
            print("API Check Error:", e)
        return 0
            
    def evaluate(self, password):
        if not self.pipeline:
            return {"error": "AI Model not loaded."}
            
        prediction = self.pipeline.predict([password])[0]
        
        strength_map = {0: "Weak", 1: "Medium", 2: "Strong"}
        ai_strength = strength_map.get(prediction, "Unknown")
        
        pwned_count = self.check_hibp(password)
        
        if pwned_count > 0:
            ai_strength = "Weak (Compromised)"
            
        structural_feats = PasswordFeatureExtractor().transform([password])[0]
        entropy_val = structural_feats[1]
            
        return {
            "password": password,
            "ai_strength": ai_strength,
            "pwned_count": pwned_count,
            "entropy": round(entropy_val, 2),
            "crack_time": calculate_crack_time(password),
            "length": len(password)
        }
