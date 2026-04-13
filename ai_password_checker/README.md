# AI-Based Password Strength Checker

An AI-powered tool to classify passwords into "Weak", "Medium", or "Strong" categories based on machine learning (Random Forest and TF-IDF character extraction).

## Project Structure
- `data/`: Put your real password datasets here. Includes a dummy data generator script.
- `models/`: Where the trained `.pkl` files (Model and Vectorizer) are saved after training.
- `src/`: Core logic for training and prediction.
- `app.py`: CLI application for testing the AI via the terminal.

## How to setup and run

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Generate Dummy Data** (Or put your real `passwords.csv` in the `data/` folder).
   ```bash
   python data/generate_dummy_data.py
   ```

3. **Train the Model**
   ```bash
   python src/train_model.py
   ```

4. **Run the Application**
   ```bash
   python app.py
   ```
