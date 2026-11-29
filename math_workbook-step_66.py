# === Stage 66: Тесты запросов ===
# Project: MathWorkbook
def filter_by_status(exercises, status):
    return [ex for ex in exercises if ex["status"] == status]


def filter_by_topic(exercises, topic):
    return [ex for ex in exercises if ex["topic"] == topic]


def filter_by_difficulty(exercises, difficulty):
    return [ex for ex in exercises if ex["difficulty"] == difficulty]


def filter_by_status_and_topic(exercises, status, topic):
    return [
        ex for ex in exercises if ex["status"] == status and ex["topic"] == topic
    ]


def sort_by_difficulty(exercises):
    order = {"easy": 0, "medium": 1, "hard": 2}
    return sorted(exercises, key=lambda ex: order.get(ex["difficulty"], 99))


def sort_by_topic(exercises):
    return sorted(exercises, key=lambda ex: ex["topic"])


def sort_by_status(exercises):
    order = {"new": 0, "in_progress": 1, "solved": 2, "errored": 3}
    return sorted(exercises, key=lambda ex: order.get(ex["status"], 99))


def sort_by_difficulty_then_topic(exercises):
    order = {"easy": 0, "medium": 1, "hard": 2}
    return sorted(
        exercises,
        key=lambda ex: (order.get(ex["difficulty"], 99), ex["topic"]),
    )


def search_by_condition(exercises, predicate):
    return [ex for ex in exercises if predicate(ex)]


def search_by_topic_and_keyword(exercises, topic, keyword):
    return [
        ex
        for ex in exercises
        if ex["topic"] == topic and keyword.lower() in ex["statement"].lower()
    ]


def search_by_difficulty_and_keyword(exercises, difficulty, keyword):
    return [
        ex
        for ex in exercises
        if ex["difficulty"] == difficulty
        and keyword.lower() in ex["statement"].lower()
    ]


def filter_and_sort(exercises, status=None, topic=None, difficulty=None):
    result = exercises
    if status is not None:
        result = filter_by_status(result, status)
    if topic is not None:
        result = filter_by_topic(result, topic)
    if difficulty is not None:
        result = filter_by_difficulty(result, difficulty)
    return sort_by_difficulty_then_topic(result)


def sort_exercises(exercises, key="difficulty_then_topic"):
    if key == "difficulty_then_topic":
        return sort_by_difficulty_then_topic(exercises)
    if key == "topic":
        return sort_by_topic(exercises)
    if key == "status":
        return sort_by_status(exercises)
    if key == "difficulty":
        return sort_by_difficulty(exercises)
    return exercises
