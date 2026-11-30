# === Stage 69: Проверка целостности ===
# Project: MathWorkbook
def sanitize_problem(problem):
    """Validate and repair a single problem record in place."""
    if not isinstance(problem, dict):
        return False

    if not isinstance(problem.get("condition"), str) or not problem["condition"].strip():
        problem["condition"] = "Problem condition is missing."
        return True

    if not isinstance(problem.get("topic"), str) or not problem["topic"].strip():
        problem["topic"] = "General mathematics"
        return True

    try:
        problem["difficulty"] = int(problem["difficulty"])
    except (TypeError, ValueError):
        problem["difficulty"] = 1
        return True

    problem["status"] = problem.get("status", "pending")
    return False


def sanitize_attempt(attempt):
    """Validate and repair a single attempt record in place."""
    if not isinstance(attempt, dict):
        return False

    problem_id = attempt.get("problem_id")
    if problem_id is None or not isinstance(problem_id, int):
        attempt["problem_id"] = None
        return True

    if not isinstance(attempt.get("result"), str) or not attempt["result"].strip():
        attempt["result"] = "unsolved"
        return True

    try:
        attempt["score"] = int(attempt["score"])
    except (TypeError, ValueError):
        attempt["score"] = 0
        return True

    attempt["timestamp"] = attempt.get("timestamp", 0)
    return False


def repair_dataset(projects):
    """Repair every problem and attempt in the given dataset."""
    repaired_count = 0

    for project in projects:
        if not isinstance(project, dict):
            continue

        problems = project.get("problems")
        if isinstance(problems, list):
            for problem in problems:
                if isinstance(problem, dict) and sanitize_problem(problem):
                    repaired_count += 1

        attempts = project.get("attempts")
        if isinstance(attempts, list):
            for attempt in attempts:
                if isinstance(attempt, dict) and sanitize_attempt(attempt):
                    repaired_count += 1

    return repaired_count


def check_integrity(projects):
    """Return a summary report about data integrity of the dataset."""
    report = {
        "total_projects": 0,
        "total_problems": 0,
        "total_attempts": 0,
        "repaired": 0,
    }

    for project in projects:
        if not isinstance(project, dict):
            continue
        report["total_projects"] += 1

        problems = project.get("problems")
        if isinstance(problems, list):
            report["total_problems"] += len(problems)

        attempts = project.get("attempts")
        if isinstance(attempts, list):
            report["total_attempts"] += len(attempts)

    report["repaired"] = repair_dataset(projects)
    return report
