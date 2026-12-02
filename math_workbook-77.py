# === Stage 77: Демонстрационный сценарий ===
# Project: MathWorkbook
def demo():
    """Show the main scenario: create a task, make attempts, and report."""

    class Task:
        def __init__(self, condition, topic, difficulty):
            self.condition = condition
            self.topic = topic
            self.difficulty = difficulty
            self.status = "pending"

        def __repr__(self):
            return (f"Task(condition={self.condition!r}, "
                    f"topic={self.topic!r}, "
                    f"difficulty={self.difficulty!r}, "
                    f"status={self.status!r})")

    class Attempt:
        def __init__(self, task, correct, feedback):
            self.task = task
            self.correct = correct
            self.feedback = feedback

        def __repr__(self):
            return (f"Attempt(task={self.task!r}, "
                    f"correct={self.correct!r}, "
                    f"feedback={self.feedback!r})")

    task = Task(
        condition="Solve for x: 2x + 6 = 20",
        topic="linear-equations",
        difficulty="medium",
    )
    print("Initial task:", task)

    first_attempt = Attempt(task, correct=False,
                            feedback="Check the arithmetic on both sides.")
    task.status = "in_progress"
    print("After first attempt:", task)
    print("First attempt:", first_attempt)

    second_attempt = Attempt(task, correct=True,
                             feedback="Great job, the answer is correct.")
    task.status = "solved"
    print("After second attempt:", task)
    print("Second attempt:", second_attempt)
