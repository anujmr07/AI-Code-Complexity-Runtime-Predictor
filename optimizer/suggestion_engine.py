def get_suggestions(features):
    suggestions = []
    
    if features.get("nested_loops", 0) > 1:
        suggestions.append("Detected high loop nesting depth. Consider optimizing algorithms or using vectorized operations with NumPy.")
    elif features.get("nested_loops", 0) == 1:
        suggestions.append("Detected nested loops (O(n^2)). Check if they can be replaced by hash maps or better data structures.")
        
    if features.get("recursion", 0) == 1:
        suggestions.append("Recursion detected. Consider using memoization or an iterative approach to prevent stack overflow and improve performance.")
        
    if features.get("list_ops", 0) > 5:
        suggestions.append("Many list operations detected. Using NumPy arrays might be more efficient for large datasets.")
        
    if features.get("dict_ops", 0) > 5:
        suggestions.append("Frequent dictionary lookups detected. Ensure hash collisions are minimized if keys are complex.")

    if not suggestions:
        suggestions.append("Code looks relatively efficient based on structural analysis.")
        
    return suggestions
