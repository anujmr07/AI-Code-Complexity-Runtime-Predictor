import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def train():
    # Load dataset
    dataset_path = os.path.join(os.path.dirname(__file__), '..', 'dataset', 'complexity_dataset.csv')
    df = pd.read_csv(dataset_path)
    
    X = df.drop('complexity', axis=1)
    y = df['complexity']
    
    # Initialize and train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    
    # Save model
    model_dir = os.path.dirname(__file__)
    model_path = os.path.join(model_dir, 'saved_model.pkl')
    joblib.dump(model, model_path)
    print(f"Model trained and saved to {model_path}")

if __name__ == "__main__":
    train()
