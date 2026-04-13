import math
from collections import Counter
from sklearn.base import BaseEstimator, TransformerMixin

def word_to_char_list(word):
    return [char for char in str(word)]

def calculate_entropy(password):
    """Calculates Shannon Entropy to determine internal randomness."""
    if not password:
        return 0
    entropy = 0
    for x in Counter(str(password)).values():
        p_x = float(x) / len(str(password))
        if p_x > 0:
            entropy += - p_x * math.log(p_x, 2)
    return entropy

def extract_structural_features(password):
    """Extracts lengths, entropy, and character type counts."""
    password = str(password)
    length = len(password)
    entropy = calculate_entropy(password)
    num_upper = sum(1 for c in password if c.isupper())
    num_lower = sum(1 for c in password if c.islower())
    num_digits = sum(1 for c in password if c.isdigit())
    num_symbols = sum(1 for c in password if not c.isalnum())
    
    return [length, entropy, num_upper, num_lower, num_digits, num_symbols]

class PasswordFeatureExtractor(BaseEstimator, TransformerMixin):
    """A scikit-learn compatible transformer to inject our structural features."""
    def fit(self, X, y=None):
        return self
        
    def transform(self, X):
        return [extract_structural_features(p) for p in X]

def calculate_crack_time(password):
    if not password: return "0 seconds"
    pool = 0
    if any(c.islower() for c in password): pool += 26
    if any(c.isupper() for c in password): pool += 26
    if any(c.isdigit() for c in password): pool += 10
    if any(not c.isalnum() for c in password): pool += 32
    if pool == 0: pool = 256
    
    combinations = pool ** len(password)
    guesses_per_sec = 10_000_000_000
    seconds = combinations / guesses_per_sec
    
    if seconds < 1: return "Instant"
    if seconds < 60: return f"{int(seconds)} seconds"
    if seconds < 3600: return f"{int(seconds / 60)} minutes"
    if seconds < 86400: return f"{int(seconds / 3600)} hours"
    if seconds < 31536000: return f"{int(seconds / 86400)} days"
    if seconds < 3153600000: return f"{int(seconds / 31536000)} years"
    return "Centuries"
