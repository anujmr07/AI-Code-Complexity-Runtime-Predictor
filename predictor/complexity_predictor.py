import joblib
import os
import pandas as pd

class ComplexityPredictor:
    def __init__(self):
        model_path = os.path.join(os.path.dirname(__file__), '..', 'model', 'saved_model.pkl')
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"Model file not found at {model_path}. Please run train_model.py first.")
        self.model = joblib.load(model_path)
        
        self.growth_explanations = {
            "O(1)": "Constant time: Runtime remains consistent regardless of input size.",
            "O(log n)": "Logarithmic growth: Runtime increases slowly as input size grows.",
            "O(n)": "Linear growth: Runtime increases proportionally with input size.",
            "O(n^2)": "Quadratic growth: Runtime increases significantly with input size (nested loops).",
            "O(n^3)": "Cubic growth: Runtime increases very rapidly (deeply nested loops).",
            "O(n^4)": "Higher-order polynomial growth: Extremely inefficient for large inputs."
        }

    def predict(self, features):
        # Convert features dict to DataFrame for scikit-learn
        feature_df = pd.DataFrame([features])
        
        # Ensure correct column order
        cols = ["loops", "nested_loops", "functions", "recursion", "ifs", "list_ops", "dict_ops"]
        feature_df = feature_df[cols]
        
        prediction = self.model.predict(feature_df)[0]
        explanation = self.growth_explanations.get(prediction, "Complex growth behavior.")
        
        return prediction, explanation
