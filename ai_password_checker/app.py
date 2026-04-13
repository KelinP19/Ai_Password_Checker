from src.predictor import PasswordAI
import sys

def main():
    print("=========================================")
    print("     AI-based Password Strength Checker  ")
    print("=========================================")
    
    try:
        ai = PasswordAI()
        print("[+] Model loaded successfully!\n")
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Please prepare data and train the model first by running:\n  python src/train_model.py")
        sys.exit(1)
        
    print("Type your password to see its predicted strength.")
    print("Type 'quit' or 'exit' to stop.\n")
    
    while True:
        try:
            pwd = input("Enter Password: ")
        except KeyboardInterrupt:
            break
            
        if pwd.lower() in ['quit', 'exit']:
            break
            
        if not pwd.strip():
            print("Please enter a valid password.")
            continue
            
        strength = ai.check_strength(pwd)
        
        # Add simple coloring to terminal output
        if strength == "Weak":
            color_strength = "\033[91mWeak\033[0m" # Red
        elif strength == "Medium":
            color_strength = "\033[93mMedium\033[0m" # Yellow
        else:
            color_strength = "\033[92mStrong\033[0m" # Green
            
        print(f"-> AI Evaluated Strength: {color_strength}\n")

if __name__ == '__main__':
    main()
