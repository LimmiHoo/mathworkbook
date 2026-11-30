# === Stage 70: Замеры производительности ===
# Project: MathWorkbook
import time
import random


def build_demo_records(count):
    records = []
    topics = [
        "arithmetic",
        "algebra",
        "geometry",
        "trigonometry",
        "calculus",
        "statistics",
    ]
    difficulties = ["easy", "medium", "hard"]
    statuses = ["pending", "attempted", "solved", "error"]
    for i in range(count):
        task_id = f"task_{i}"
        attempt_id = f"attempt_{i}"
        records.append(
            {
                "task_id": task_id,
                "topic": random.choice(topics),
                "difficulty": random.choice(difficulties),
                "status": random.choice(statuses),
                "attempt_id": attempt_id,
                "statement": f"Solve problem {i} for {topics[0]}.",
            }
        )
    return records


def measure_operation(func, records, iterations=5):
    best_time = float("inf")
    for _ in range(iterations):
        start = time.perf_counter()
        func(records)
        elapsed = time.perf_counter() - start
        if elapsed < best_time:
            best_time = elapsed
    return best_time


def find_records_by_topic(records, topic):
    return [r for r in records if r["topic"] == topic]


def find_records_by_status(records, status):
    return [r for r in records if r["status"] == status]


def find_records_by_difficulty(records, difficulty):
    return [r for r in records if r["difficulty"] == difficulty]


def find_task_by_id(records, task_id):
    for record in records:
        if record["task_id"] == task_id:
            return record
    return None


def find_attempts_for_task(records, task_id):
    return [r for r in records if r["task_id"] == task_id]


def count_records(records):
    return len(records)


def summarize_records(records):
    summary = {
        "total": len(records),
        "by_topic": {},
        "by_status": {},
        "by_difficulty": {},
    }
    for record in records:
        summary["by_topic"][record["topic"]] = summary["by_topic"].get(record["topic"], 0) + 1
        summary["by_status"][record["status"]] = summary["by_status"].get(record["status"], 0) + 1
        summary["by_difficulty"][record["difficulty"]] = (
            summary["by_difficulty"].get(record["difficulty"], 0) + 1
        )
    return summary


def main():
    records = build_demo_records(1000)
    operations = [
        ("find_records_by_topic", lambda rs: find_records_by_topic(rs, "algebra")),
        ("find_records_by_status", lambda rs: find_records_by_status(rs, "solved")),
        ("find_records_by_difficulty", lambda rs: find_records_by_difficulty(rs, "hard")),
        ("find_task_by_id", lambda rs: find_task_by_id(rs, "task_500")),
        ("find_attempts_for_task", lambda rs: find_attempts_for_task(rs, "task_500")),
        ("count_records", lambda rs: count_records(rs)),
        ("summarize_records", lambda rs: summarize_records(rs)),
    ]
    results = {}
    for name, func in operations:
        elapsed = measure_operation(func, records)
        results[name] = elapsed
        print(f"{name}: {elapsed * 1000:.4f} ms")
    print(f"total records: {len(records)}")
    print(f"summary: {summarize_records(records)}")


if __name__ == "__main__":
    main()
