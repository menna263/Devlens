
import ast
import re
from pathlib import Path


SUPPORTED_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx"
}


def analyze_source_file(file_path: str, source_code: str) -> dict:
    """
    Extract code characteristics from a source file.
    These features will later be used by our ML model.
    """

    extension = Path(file_path).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(f"Unsupported file type: {extension}")

    lines = source_code.splitlines()

    non_empty_lines = [
        line for line in lines if line.strip()
    ]

    features = {
        "file_path": file_path,
        "language": extension.lstrip("."),
        "total_lines": len(lines),
        "code_lines": len(non_empty_lines),
        "function_count": 0,
        "class_count": 0,
        "branch_count": 0,
        "loop_count": 0,
        "exception_count": 0,
        "import_count": 0,
        "todo_count": len(
            re.findall(r"\b(TODO|FIXME)\b", source_code, re.I)
        ),
        "long_line_count": sum(
            1 for line in lines if len(line) > 120
        ),
        "average_function_length": 0.0,
        "max_function_length": 0,
    }

    if extension == ".py":
        features.update(analyze_python_code(source_code))

    else:
        features.update(analyze_javascript_code(source_code))

    return features


def analyze_python_code(source_code: str) -> dict:
    """Extract structural features using Python AST."""

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        return {
            "function_count": 0,
            "class_count": 0,
            "branch_count": 0,
            "loop_count": 0,
            "exception_count": 0,
            "import_count": 0,
            "average_function_length": 0.0,
            "max_function_length": 0,
        }

    functions = [
        node for node in ast.walk(tree)
        if isinstance(
            node, (ast.FunctionDef, ast.AsyncFunctionDef)
        )
    ]

    classes = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.ClassDef)
    ]

    branches = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.If, ast.IfExp))
    ]

    loops = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.For, ast.AsyncFor, ast.While))
    ]

    exceptions = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.Try, ast.Raise))
    ]

    imports = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.Import, ast.ImportFrom))
    ]

    function_lengths = [
        node.end_lineno - node.lineno + 1
        for node in functions
        if node.end_lineno is not None
    ]

    return {
        "function_count": len(functions),
        "class_count": len(classes),
        "branch_count": len(branches),
        "loop_count": len(loops),
        "exception_count": len(exceptions),
        "import_count": len(imports),
        "average_function_length": (
            round(sum(function_lengths) / len(function_lengths), 2)
            if function_lengths else 0.0
        ),
        "max_function_length": (
            max(function_lengths) if function_lengths else 0
        ),
    }


def analyze_javascript_code(source_code: str) -> dict:
    """Extract basic structural features from JS and TS files."""

    function_count = len(re.findall(
        r"\bfunction\b|=>", source_code
    ))

    class_count = len(re.findall(
        r"\bclass\s+\w+", source_code
    ))

    branch_count = len(re.findall(
        r"\bif\s*\(|\bswitch\s*\(|\?\s*[^?:]",
        source_code
    ))

    loop_count = len(re.findall(
        r"\b(for|while|do)\b", source_code
    ))

    exception_count = len(re.findall(
        r"\b(try|catch|throw)\b", source_code
    ))

    import_count = len(re.findall(
        r"\b(import|require)\b", source_code
    ))

    return {
        "function_count": function_count,
        "class_count": class_count,
        "branch_count": branch_count,
        "loop_count": loop_count,
        "exception_count": exception_count,
        "import_count": import_count,
        "average_function_length": 0.0,
        "max_function_length": 0,
    }
