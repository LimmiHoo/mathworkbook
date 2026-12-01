# === Stage 72: Генератор демо-данных ===
# Project: MathWorkbook
import random
import string


def _random_problem_id(rng: random.Random) -> str:
    alphabet = string.ascii_lowercase + string.digits
    return "".join(rng.choice(alphabet) for _ in range(8))


def _random_topic(rng: random.Random) -> str:
    templates = [
        "arithmetic",
        "algebra",
        "geometry",
        "trigonometry",
        "statistics",
        "calculus",
        "number_theory",
        "linear_algebra",
    ]
    return rng.choice(templates)


def _random_difficulty(rng: random.Random) -> str:
    return rng.choice(["easy", "medium", "hard"])


def _random_condition(rng: random.Random, topic: str) -> str:
    words = {
        "arithmetic": "Solve the given arithmetic expression.",
        "algebra": "Find the value of the unknown variable.",
        "geometry": "Compute the requested geometric quantity.",
        "trigonometry": "Determine the trigonometric ratio.",
        "statistics": "Calculate the statistical measure.",
        "calculus": "Evaluate the given derivative or integral.",
        "number_theory": "Find all integer solutions.",
        "linear_algebra": "Solve the system of linear equations.",
    }
    return words.get(topic, "Solve the given problem.")


def _random_solution(rng: random.Random) -> str:
    steps = int(rng.uniform(1, 5))
    lines = []
    for _ in range(steps):
        lines.append(f"Step {_ + 1}: {rng.choice(['Simplify', 'Isolate', 'Substitute', 'Integrate', 'Differentiate'])} the expression.")
    lines.append(f"Final answer: {rng.randint(-50, 50)}")
    return "\n".join(lines)


def _random_error(rng: random.Random) -> str:
    mistakes = [
        "Sign error during subtraction.",
        "Incorrect order of operations.",
        "Wrong value substituted into the formula.",
        "Forgot to distribute the factor.",
        "Misread the sign of the exponent.",
        "Division by a non-zero number performed incorrectly.",
    ]
    return rng.choice(mistakes)


def _random_status(rng: random.Random) -> str:
    return rng.choice(["pending", "in_progress", "solved", "failed"])


def _generate_problem(rng: random.Random) -> dict:
    return {
        "id": _random_problem_id(rng),
        "condition": _random_condition(rng, _random_topic(rng)),
        "topic": _random_topic(rng),
        "difficulty": _random_difficulty(rng),
        "solution": _random_solution(rng),
        "errors": [_random_error(rng)],
        "status": _random_status(rng),
    }


def _generate_attempt(rng: random.Random, problem_id: str, correct: bool) -> dict:
    return {
        "id": _random_problem_id(rng),
        "problem_id": problem_id,
        "answer": rng.randint(-100, 100),
        "is_correct": correct,
        "timestamp": f"2024-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}T{rng.randint(0, 23):02d}:{rng.randint(0, 59):02d}:00",
    }


def generate_demo_dataset(seed: int = 12345, n_problems: int = 1000,
                          n_attempts_per_problem: int = 3) -> dict:
    rng = random.Random(seed)
    problems = [_generate_problem(rng) for _ in range(n_problems)]
    problem_ids = [problem["id"] for problem in problems]

    attempts = []
    for problem in problems:
        for index in range(n_attempts_per_problem):
            correct = rng.random() < 0.6
            attempts.append(_generate_attempt(rng, problem["id"], correct))

    return {
        "seed": seed,
        "n_problems": n_problems,
        "n_attempts": len(attempts),
        "problems": problems,
        "attempts": attempts,
    }


def main() -> None:
    dataset = generate_demo_dataset(seed=42, n_problems=500, n_attempts_per_problem=2)
    print(f"Generated dataset with seed {dataset['seed']}")
    print(f"Total problems: {dataset['n_problems']}")
    print(f"Total attempts: {dataset['n_attempts']}")
    print(f"Sample problem id: {dataset['problems'][0]['id']}")
    print(f"Sample attempt id: {dataset['attempts'][0]['id']}")


if __name__ == "__main__":
    main()
