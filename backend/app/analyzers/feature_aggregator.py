
def aggregate_repository_features(scan_result: dict) -> dict:
    """
    Combine individual file features into repository-level features.
    """

    files = scan_result.get("analyzed_files", [])

    if not files:
        return {
            "total_files": 0,
            "total_lines": 0,
            "total_code_lines": 0,
            "total_functions": 0,
            "total_classes": 0,
            "total_branches": 0,
            "total_loops": 0,
            "total_exceptions": 0,
            "total_imports": 0,
            "total_todos": 0,
            "total_long_lines": 0,
            "average_function_length": 0.0,
            "max_function_length": 0,
        }

    total_functions = sum(
        file["function_count"] for file in files
    )

    total_function_length = sum(
        file["average_function_length"] * file["function_count"]
        for file in files
    )

    return {
        "total_files": len(files),

        "total_lines": sum(
            file["total_lines"] for file in files
        ),

        "total_code_lines": sum(
            file["code_lines"] for file in files
        ),

        "total_functions": total_functions,

        "total_classes": sum(
            file["class_count"] for file in files
        ),

        "total_branches": sum(
            file["branch_count"] for file in files
        ),

        "total_loops": sum(
            file["loop_count"] for file in files
        ),

        "total_exceptions": sum(
            file["exception_count"] for file in files
        ),

        "total_imports": sum(
            file["import_count"] for file in files
        ),

        "total_todos": sum(
            file["todo_count"] for file in files
        ),

        "total_long_lines": sum(
            file["long_line_count"] for file in files
        ),

        "average_function_length": (
            round(total_function_length / total_functions, 2)
            if total_functions else 0.0
        ),

        "max_function_length": max(
            (file["max_function_length"] for file in files),
            default=0
        ),
    }
