# === Stage 73: Обработка ошибок верхнего уровня ===
# Project: MathWorkbook
class WorkbookError(Exception):
    """Base class for all MathWorkbook errors."""


class TaskNotFoundError(WorkbookError):
    """Raised when a referenced task id does not exist."""


class SolutionError(WorkbookError):
    """Raised when a provided solution is incorrect."""


class RunResult:
    def __init__(self, task_id, status, message):
        self.task_id = task_id
        self.status = status
        self.message = message

    def __repr__(self):
        return (
            "RunResult(task_id=%r, status=%r, message=%r)"
            % (self.task_id, self.status, self.message)
        )


EXIT_OK = 0
EXIT_TASK_NOT_FOUND = 1
EXIT_BAD_INPUT = 2
EXIT_SOLUTION_ERROR = 3


def build_task_index(tasks):
    index = {}
    for task in tasks:
        key = task["task_id"]
        if key in index:
            raise WorkbookError("duplicate task id: %r" % key)
        index[key] = task
    return index


def resolve_task(task_index, task_id):
    if task_id not in task_index:
        raise TaskNotFoundError("task not found: %r" % task_id)
    return task_index[task_id]


def check_solution(task, solution):
    expected = task["expected_solution"]
    if solution != expected:
        raise SolutionError(
            "wrong answer for task %r: got %r, expected %r"
            % (task["task_id"], solution, expected)
        )


def run_task(task_index, task_id, solution):
    task = resolve_task(task_index, task_id)
    check_solution(task, solution)
    return RunResult(task_id, "solved", "task solved successfully")


def run_task_with_recovery(task_index, task_id, solution):
    try:
        return run_task(task_index, task_id, solution)
    except TaskNotFoundError as exc:
        return RunResult(task_id, "not_found", str(exc))
    except SolutionError as exc:
        return RunResult(task_id, "solution_error", str(exc))
    except KeyError as exc:
        return RunResult(task_id, "bad_input", "missing field: %r" % exc)


def run_task_with_exit_code(task_index, task_id, solution):
    result = run_task_with_recovery(task_index, task_id, solution)
    if result.status == "not_found":
        return EXIT_TASK_NOT_FOUND
    if result.status == "solution_error":
        return EXIT_SOLUTION_ERROR
    if result.status == "bad_input":
        return EXIT_BAD_INPUT
    return EXIT_OK
