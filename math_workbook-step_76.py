# === Stage 76: Вспомогательные функции ===
# Project: MathWorkbook
def create_task(text, topic, difficulty, solved):
    return Task(text=text, topic=topic, difficulty=difficulty, solved=solved)


def add_task(tasks, task):
    tasks.append(task)
    return tasks


def find_task_by_id(tasks, task_id):
    for task in tasks:
        if task.id == task_id:
            return task
    return None


def mark_task_solved(task, solved):
    task.solved = solved
    return task


def add_attempt(tasks, task, text, correct):
    tasks.append(AccessAttempt(task=task, text=text, correct=correct))
    return tasks


def count_solved(tasks):
    return sum(1 for task in tasks if task.solved)


def get_task_statistics(tasks):
    solved = count_solved(tasks)
    total = len(tasks)
    return {"solved": solved, "total": total, "accuracy": solved / total if total else 0.0}
