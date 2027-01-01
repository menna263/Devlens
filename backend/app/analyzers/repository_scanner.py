
from pathlib import Path

from app.analyzers.source_analyzer import analyze_source_file


SUPPORTED_EXTENSIONS = {
    ".py", ".js", ".jsx", ".ts", ".tsx"
}

IGNORED_DIRECTORIES = {
    ".git",
    ".venv",
    "venv",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
    ".next",
    "coverage"
}

MAX_FILE_SIZE = 1_000_000  # 1 MB


def scan_repository(repository_path: str) -> dict:
    """
    Discover supported source files and extract their features.
    """

    root = Path(repository_path).resolve()

    if not root.exists() or not root.is_dir():
        raise ValueError("Invalid repository directory.")

    analyzed_files = []
    skipped_files = []

    for file_path in root.rglob("*"):

        if not file_path.is_file():
            continue

        relative_path = file_path.relative_to(root)

        if any(
            part in IGNORED_DIRECTORIES
            for part in relative_path.parts
        ):
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        if file_path.stat().st_size > MAX_FILE_SIZE:
            skipped_files.append(str(relative_path))
            continue

        try:
            source_code = file_path.read_text(
                encoding="utf-8",
                errors="replace"
            )

            features = analyze_source_file(
                str(relative_path),
                source_code
            )

            analyzed_files.append(features)

        except (OSError, ValueError) as error:
            skipped_files.append(str(relative_path))

    return {
        "repository_path": str(root),
        "total_files": len(analyzed_files),
        "analyzed_files": analyzed_files,
        "skipped_files": skipped_files
    }
