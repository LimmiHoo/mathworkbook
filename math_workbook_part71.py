# === Stage 71: Индексы по полям ===
# Project: MathWorkbook
def build_indexes(tasks):
    condition_index = {}
    topic_index = {}
    for task in tasks:
        condition = task["condition"]
        topic = task["topic"]
        condition_index.setdefault(condition, []).append(task)
        topic_index.setdefault(topic, []).append(task)
    return condition_index, topic_index


def search_by_condition(condition_index, condition):
    return sorted(condition_index.get(condition, []), key=_task_sort_key)


def search_by_topic(topic_index, topic):
    return sorted(topic_index.get(topic, []), key=_task_sort_key)


def search_by_condition_and_topic(condition_index, topic_index, condition, topic):
    candidates = condition_index.get(condition, [])
    if not candidates:
        return []
    return [task for task in candidates if task["topic"] == topic]


def _task_sort_key(task):
    return (task["difficulty"], task["status"], task["id"])
