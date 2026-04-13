import pandas as pd
import os
import random

DATA_DIR = os.path.dirname(__file__)

def generate_data():
    data = []
    
    # Weak Passwords (Class 0)
    weak_passes = ['password', '123456', '12345678', 'qwerty', '12345', '123456789', 'password123', 'admin', 'iloveyou', '111111']
    for p in weak_passes:
        data.append({'password': p, 'strength': 0})
        
    # Medium Passwords (Class 1) - some mix of letters, numbers, slightly longer
    medium_passes = ['Password1', 'Qwerty1234!', 'JohnDoe1990', 'admin12345', 'summer2024', 'Welcome01']
    for p in medium_passes:
        data.append({'password': p, 'strength': 1})
        
    # Strong Passwords (Class 2) - mix of caps, lower, num, spec, long length
    strong_passes = ['xR3$kP9@m_Lq!', 'B7#mPq2*vL1$', 'Zk@9!pL4#wXy', 'aA1!bB2@cC3#', '^T4yR*8k!dPz', 'K9!v#Lp2$mXq']
    for p in strong_passes:
        data.append({'password': p, 'strength': 2})
        
    df = pd.DataFrame(data)
    
    # Shuffle the dataset to mix classes
    df = df.sample(frac=1).reset_index(drop=True)
    
    out_path = os.path.join(DATA_DIR, 'passwords.csv')
    df.to_csv(out_path, index=False)
    
    print("==================================================")
    print(f"Generated {len(df)} dummy passwords.")
    print(f"Saved to: {out_path}")
    print("Note: This dataset is TINY and only meant for ensuring the pipeline runs.")
    print("Replace this CSV with a real dataset for true AI capabilities.")
    print("==================================================")

if __name__ == '__main__':
    generate_data()
