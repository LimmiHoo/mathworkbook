# === Stage 78: Самопроверка ===
# Project: MathWorkbook
def self_check(applications):
    """Verify the application state without raising on missing keys."""
    problems_found = 0
    for app in applications:
        if not isinstance(app, dict):
            continue
        for field in ("problems", "attempts"):
            value = app.get(field)
            if value is None:
                problems_found += 1
                print(f"MISSING: {field} in {app.get('title')}")
            elif not isinstance(value, list):
                problems_found += 1
                print(f"WRONG TYPE: {field} in {app.get('title')}")
    return problems_found == 0


def short_report(applications):
    """Summarize the workbook for a quick readiness check."""
    total_problems = 0
    total_attempts = 0
    solved = 0
    for app in applications:
        if not isinstance(app, dict):
            continue
        for problem in app.get("problems", []):
            total_problems += 1
            if problem.get("status") == "solved":
                solved += 1
        for attempt in app.get("attempts", []):
            total_attempts += 1
    readiness = "ready" if solved > 0 else "incomplete"
    return (
        f"PROBLEMS: {total_problems}  ATTEMPTS: {total_attempts}  "
        f"SOLVED: {solved}  STATUS: {readiness}"
    )


if __name__ == "__main__":
    sample = [
        {
            "title": "arithmetic",
            "problems": [
                {"text": "2 + 2", "topic": "addition", "difficulty": "easy", "status": "solved"},
                {"text": "7 * 6", "topic": "multiplication", "difficulty": "medium", "status": "open"},
            ],
            "attempts": [
                {"problem": 0, "score": 100, "error": None},
                {"problem": 1, "score": 0, "error": "timeout"},
            ],
        }
    ]
    print(self_check([sample]))
    print(short_report([sample]))
