import ast

class FeatureExtractor(ast.NodeVisitor):
    def __init__(self):
        self.features = {
            "loops": 0,
            "nested_loops": 0,
            "functions": 0,
            "recursion": 0,
            "ifs": 0,
            "list_ops": 0,
            "dict_ops": 0
        }
        self.loop_depth = 0
        self.max_loop_depth = 0
        self.function_names = set()

    def visit_FunctionDef(self, node):
        self.features["functions"] += 1
        self.function_names.add(node.name)
        
        # Check for simple recursion (function calling itself)
        for child in ast.walk(node):
            if isinstance(child, ast.Call):
                if isinstance(child.func, ast.Name) and child.func.id == node.name:
                    self.features["recursion"] = 1
        
        self.generic_visit(node)

    def visit_For(self, node):
        self.features["loops"] += 1
        self.loop_depth += 1
        self.max_loop_depth = max(self.max_loop_depth, self.loop_depth)
        self.generic_visit(node)
        self.loop_depth -= 1

    def visit_While(self, node):
        self.features["loops"] += 1
        self.loop_depth += 1
        self.max_loop_depth = max(self.max_loop_depth, self.loop_depth)
        self.generic_visit(node)
        self.loop_depth -= 1

    def visit_If(self, node):
        self.features["ifs"] += 1
        self.generic_visit(node)

    def visit_Call(self, node):
        # Detecting list and dict operations (simplified)
        if isinstance(node.func, ast.Attribute):
            if node.func.attr in ['append', 'extend', 'insert', 'pop', 'remove', 'clear', 'index', 'count', 'sort', 'reverse']:
                self.features["list_ops"] += 1
            elif node.func.attr in ['keys', 'values', 'items', 'get', 'update', 'popitem']:
                self.features["dict_ops"] += 1
        self.generic_visit(node)

    def visit_ListComp(self, node):
        self.features["list_ops"] += 1
        self.generic_visit(node)

    def visit_DictComp(self, node):
        self.features["dict_ops"] += 1
        self.generic_visit(node)

def extract_features(code):
    try:
        tree = ast.parse(code)
        extractor = FeatureExtractor()
        extractor.visit(tree)
        features = extractor.features
        features["nested_loops"] = max(0, extractor.max_loop_depth - 1)
        return features
    except Exception as e:
        return {"error": str(e)}
