from flask import Flask, render_template, request, jsonify
from src.predictor import AdvancedPasswordAI

app = Flask(__name__)
ai = None

try:
    ai = AdvancedPasswordAI()
except Exception as e:
    print(f"Failed to load AI on startup: {e}")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/evaluate', methods=['POST'])
def evaluate():
    data = request.json
    password = data.get('password', '')
    
    if not password:
        return jsonify({"error": "Empty password"}), 400
        
    # Lazy auto-reloading: If we didn't have the model, try loading it now!
    if ai and getattr(ai, 'pipeline', None) is None:
        try:
            ai.load_model()
        except:
            pass

    if ai and getattr(ai, 'pipeline', None) is not None:
        result = ai.evaluate(password)
        return jsonify(result)
    else:
        return jsonify({"error": "AI Model is not trained yet! Please wait... did you run `python src/train_model.py`?"}), 500

if __name__ == '__main__':
    print("====================================")
    print("Starting AI Web Application...")
    print("Go to http://127.0.0.1:5000")
    print("====================================")
    app.run(debug=True, port=5000)
