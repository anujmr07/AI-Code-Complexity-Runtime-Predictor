# AI Code Complexity & Runtime Predictor

This tool analyzes Python source code using AST (Abstract Syntax Tree) parsing and a Machine Learning model (Random Forest) to predict its time complexity and runtime growth behavior. It also provides automated optimization suggestions.

## Architecture

1. **AST Parser**: Extracts structural features from Python code (loops, recursion, nesting, etc.).
2. **Feature Extraction**: Converts code into a numerical vector of features.
3. **ML Model**: A RandomForestClassifier trained on synthetic patterns to classify complexity.
4. **Optimization Engine**: A rule-based system providing actionable feedback.

## Installation

1. Clone or download the project.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Train the model (first-time setup):
   ```bash
   python model/train_model.py
   ```

## Usage

Analyze a file:
```bash
python main.py --file examples/sample_code.py
```

Analyze pasted code:
```bash
python main.py --code "for i in range(n): print(i)"
```

## Example Output

```text
========================================
      CODE ANALYSIS REPORT
========================================

[Structural Features]
- Loops detected: 2
- Max Nested Depth: 1
- Functions: 1
- Recursion: No
- If Statements: 0

[Complexity Prediction]
- Predicted Time Complexity: O(n^2)
- Runtime Growth: Quadratic growth: Runtime increases significantly with input size.

[Optimization Suggestions]
1. Detected nested loops (O(n^2)). Check if they can be replaced by hash maps or better data structures.
========================================
```


