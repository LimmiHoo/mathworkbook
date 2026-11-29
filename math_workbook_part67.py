# === Stage 67: Тесты граничных случаев ===
# Project: MathWorkbook
import datetime


def _is_empty_value(value):
    """Return True if value is an empty string or a None-like field."""
    return value is None or (isinstance(value, str) and value.strip() == "")


def _is_long_value(value, threshold=10000):
    """Return True if value is a string longer than the threshold."""
    return isinstance(value, str) and len(value) > threshold


def _is_bad_date(value):
    """Return True if value cannot be parsed as an ISO date string."""
    if not isinstance(value, str) or not value.strip():
        return True
    for fmt in ("%Y-%m-%d", "%Y/%m/%d", "%d.%m.%Y"):
        try:
            datetime.datetime.strptime(value.strip(), fmt)
            return False
        except ValueError:
            continue
    return True


def _validate_problem(problem):
    """Validate a problem entity for edge cases."""
    problems = []
    if _is_empty_value(problem):
        problems.append("Problem field is empty")
    if _is_long_value(problem.get("condition", ""), threshold=10000):
        problems.append("Condition is too long")
    if _is_bad_date(problem.get("created_at")):
        problems.append("Invalid created_at date")
    if not problem.get("topic"):
        problems.append("Topic is missing")
    if problem.get("difficulty") not in ("easy", "medium", "hard"):
        problems.append("Invalid difficulty value")
    return problems


def _validate_attempt(attempt):
    """Validate an attempt entity for edge cases."""
    attempts = []
    if _is_empty_value(attempt):
        attempts.append("Attempt field is empty")
    if attempt.get("problem_id") is None:
        attempts.append("Missing problem_id")
    if attempt.get("answer") is None:
        attempts.append("Missing answer")
    if _is_bad_date(attempt.get("submitted_at")):
        attempts.append("Invalid submitted_at date")
    return attempts


def _validate_solution(solution):
    """Validate a solution entity for edge cases."""
    solutions = []
    if _is_empty_value(solution):
        solutions.append("Solution field is empty")
    if not solution.get("steps"):
        solutions.append("Solution has no steps")
    return solutions


def _validate_error(error):
    """Validate an error entity for edge cases."""
    errors = []
    if _is_empty_value(error):
        errors.append("Error field is empty")
    if not error.get("message"):
        errors.append("Error has no message")
    return errors


def validate_all(projects):
    """Return a flat list of validation problems across all projects."""
    all_issues = []
    for project in projects:
        for issue in _validate_problem(project):
            all_issues.append({"entity": "problem", "project": project.get("id"), "issue": issue})
        for issue in _validate_attempt(project.get("attempts")):
            all_issues.append({"entity": "attempt", "project": project.get("id"), "issue": issue})
        for issue in _validate_solution(project.get("solution")):
            all_issues.append({"entity": "solution", "project": project.get("id"), "issue": issue})
        for issue in _validate_error(project.get("error")):
            all_issues.append({"entity": "error", "project": project.get("id"), "issue": issue})
    return all_issues
