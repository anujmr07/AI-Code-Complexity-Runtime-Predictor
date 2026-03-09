import argparse
import sys
import os
from analyzer.feature_extractor import extract_features
from predictor.complexity_predictor import ComplexityPredictor
from optimizer.suggestion_engine import get_suggestions

def print_report(code, features, complexity, growth, suggestions):
    print("\n" + "="*40)
    print("      CODE ANALYSIS REPORT")
    print("="*40)
    
    print(f"\n[Structural Features]")
    print(f"- Loops detected: {features.get('loops')}")
    print(f"- Max Nested Depth: {features.get('nested_loops')}")
    print(f"- Functions: {features.get('functions')}")
    print(f"- Recursion: {'Yes' if features.get('recursion') else 'No'}")
    print(f"- If Statements: {features.get('ifs')}")
    
    print(f"\n[Complexity Prediction]")
    print(f"- Predicted Time Complexity: {complexity}")
    print(f"- Runtime Growth: {growth}")
    
    print(f"\n[Optimization Suggestions]")
    for i, suggestion in enumerate(suggestions, 1):
        print(f"{i}. {suggestion}")
    
    print("\n" + "="*40 + "\n")

def main():
    parser = argparse.ArgumentParser(description="AI Code Complexity & Runtime Predictor")
    parser.add_argument("--file", help="Path to the Python file to analyze")
    parser.add_argument("--code", help="Pasted code string to analyze")
    
    args = parser.parse_args()
    
    code = ""
    if args.file:
        if not os.path.exists(args.file):
            print(f"Error: File '{args.file}' not found.")
            sys.exit(1)
        with open(args.file, "r") as f:
            code = f.read()
    elif args.code:
        code = args.code
    else:
        print("Please provide source code via --file or --code.")
        sys.exit(1)
        
    # 1. Extract Features
    features = extract_features(code)
    if "error" in features:
        print(f"Error parsing code: {features['error']}")
        sys.exit(1)
        
    # 2. Predict Complexity
    try:
        predictor = ComplexityPredictor()
        complexity, growth = predictor.predict(features)
    except Exception as e:
        print(f"Prediction Error: {e}")
        print("Tip: Make sure the model is trained by running 'model/train_model.py'.")
        sys.exit(1)
        
    # 3. Get Suggestions
    suggestions = get_suggestions(features)
    
    # 4. Print Report
    print_report(code, features, complexity, growth, suggestions)

if __name__ == "__main__":
    main()
