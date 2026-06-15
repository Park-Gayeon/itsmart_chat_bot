import ast
import inspect
from typing import Dict, List, Any


class PythonParser:
    """Python 코드 분석 및 구조 추출 클래스"""
    
    def __init__(self):
        """파이썬 파서 초기화"""
        pass
    
    def analyze(self, file_path: str) -> Dict[str, Any]:
        """
        Python 파일 분석
        
        Args:
            file_path: Python 파일 경로
            
        Returns:
            파일 구조 정보
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            source_code = f.read()
        
        try:
            tree = ast.parse(source_code)
            
            return {
                'functions': self._extract_functions(tree),
                'classes': self._extract_classes(tree),
                'imports': self._extract_imports(tree),
                'docstring': ast.get_docstring(tree),
            }
        
        except SyntaxError as e:
            return {'error': str(e)}
    
    def _extract_functions(self, tree: ast.AST) -> List[Dict]:
        """함수 추출"""
        functions = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                func_info = {
                    'name': node.name,
                    'args': [arg.arg for arg in node.args.args],
                    'docstring': ast.get_docstring(node),
                    'lineno': node.lineno,
                }
                functions.append(func_info)
        
        return functions
    
    def _extract_classes(self, tree: ast.AST) -> List[Dict]:
        """클래스 추출"""
        classes = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                class_info = {
                    'name': node.name,
                    'methods': [
                        {
                            'name': n.name,
                            'args': [arg.arg for arg in n.args.args]
                        }
                        for n in node.body
                        if isinstance(n, ast.FunctionDef)
                    ],
                    'docstring': ast.get_docstring(node),
                    'lineno': node.lineno,
                }
                classes.append(class_info)
        
        return classes
    
    def _extract_imports(self, tree: ast.AST) -> List[Dict]:
        """임포트 추출"""
        imports = []
        
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append({
                        'type': 'import',
                        'module': alias.name,
                        'as': alias.asname,
                    })
            
            elif isinstance(node, ast.ImportFrom):
                for alias in node.names:
                    imports.append({
                        'type': 'from',
                        'module': node.module,
                        'name': alias.name,
                        'as': alias.asname,
                    })
        
        return imports
