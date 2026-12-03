# === Stage 79: Версия и список изменений ===
# Project: MathWorkbook
__all__ = ["PROJECT_VERSION", "CHANGELOG", "print_project_metadata", "format_version", "format_changelog"]


def format_version(version):
    return f"MathWorkbook {version}"


def format_changelog(changes):
    lines = [f"MathWorkbook {PROJECT_VERSION}"]
    for entry in changes:
        date, message = entry
        lines.append(f"  [{date}] {message}")
    return "\n".join(lines)


def print_project_metadata(changes):
    print(format_version(PROJECT_VERSION))
    print(format_changelog(changes))


PROJECT_VERSION = "0.79"

CHANGELOG = [
    ("2024-01-15", "Added task entity with fields: statement, topic, difficulty, status"),
    ("2024-01-15", "Added attempt entity to track student submissions"),
    ("2024-01-20", "Implemented module to manage math topics"),
    ("2024-01-22", "Implemented module to manage tasks"),
    ("2024-01-25", "Implemented module for recording attempts"),
    ("2024-01-28", "Implemented solution module with correctness checks"),
    ("2024-01-30", "Implemented error collection and reporting module"),
    ("2024-02-01", "Added difficulty levels: easy, medium, hard"),
    ("2024-02-05", "Added status tracking: pending, in_progress, solved"),
    ("2024-02-10", "Introduced stage-based workflow: 79 stages total"),
    ("2024-02-15", "Refactored entities to use standard library only"),
    ("2024-02-20", "Added version constant for project identification"),
    ("2024-02-22", "Added changelog data structure tracking project history"),
    ("2024-02-25", "Added metadata printing utility for version and changelog"),
    ("2024-02-28", "Documented task and attempt entities in module docstring"),
    ("2024-03-01", "Ensured all modules remain self-contained and independent"),
    ("2024-03-05", "Verified standard library compliance across all modules"),
    ("2024-03-10", "Finalized stage 79: version and changelog infrastructure"),
    ("2024-03-12", "Prepared project for future stage extensions"),
]
