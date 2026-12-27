"""Summarize the structure of a local code repository."""

from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from pathlib import Path

IGNORED_DIRECTORIES = {
    ".git",
    ".idea",
    ".pytest_cache",
    ".venv",
    "__pycache__",
    "build",
    "dist",
    "node_modules",
    "venv",
}

LANGUAGE_BY_EXTENSION = {
    ".c": "C",
    ".cc": "C++",
    ".cpp": "C++",
    ".cs": "C#",
    ".css": "CSS",
    ".go": "Go",
    ".h": "C",
    ".hpp": "C++",
    ".html": "HTML",
    ".java": "Java",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".kt": "Kotlin",
    ".php": "PHP",
    ".py": "Python",
    ".rb": "Ruby",
    ".rs": "Rust",
    ".sh": "Shell",
    ".sql": "SQL",
    ".swift": "Swift",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
}


def inspect_repository(
    root: Path, excluded: set[str] | None = None,
) -> tuple[int, int, Counter[str], Counter[str]]:
    """Return file count, total bytes, and counts by extension and language."""
    ignored = IGNORED_DIRECTORIES | (excluded or set())
    file_count = 0
    total_bytes = 0
    extensions: Counter[str] = Counter()
    languages: Counter[str] = Counter()

    for current_dir, directories, filenames in os.walk(root):
        directories[:] = sorted(
            name for name in directories if name not in ignored
        )
        for filename in filenames:
            file_path = Path(current_dir) / filename
            if file_path.is_symlink():
                continue
            try:
                total_bytes += file_path.stat().st_size
            except OSError:
                continue

            file_count += 1
            extension = file_path.suffix.lower() or "[no extension]"
            extensions[extension] += 1
            language = LANGUAGE_BY_EXTENSION.get(extension)
            if language:
                languages[language] += 1

    return file_count, total_bytes, extensions, languages


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Get a quick overview of a repository's files."
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="repository directory to inspect (default: current directory)",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="print the repository summary as JSON",
    )
    parser.add_argument(
        "--exclude",
        action="append",
        default=[],
        metavar="DIR",
        help="skip directories with this name (repeat for more names)",
    )
    args = parser.parse_args()
    root = Path(args.path).expanduser().resolve()

    if not root.is_dir():
        parser.error(f"{root} is not a directory")

    file_count, total_bytes, extensions, languages = inspect_repository(root, set(args.exclude))

    if args.json:
        report = {
            "repository": str(root),
            "file_count": file_count,
            "total_bytes": total_bytes,
            "languages": dict(languages),
            "file_types": dict(extensions),
        }
        print(json.dumps(report, indent=2, sort_keys=True))
        return

    print(f"Repository: {root}")
    print(f"Files: {file_count}")
    print(f"Total size: {total_bytes:,} bytes")

    print("Languages:")
    if languages:
        for language, count in languages.most_common():
            print(f"  {language}: {count} files")
    else:
        print("  No recognized source files found.")

    print("File types:")
    if extensions:
        for extension, count in extensions.most_common():
            print(f"  {extension}: {count}")
    else:
        print("  No files found.")


if __name__ == "__main__":
    main()
