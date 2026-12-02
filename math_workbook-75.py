# === Stage 75: События приложения ===
# Project: MathWorkbook
def subscribe(task_changed, handler=None):
    """Subscribe a handler to task change events; return an unsubscribe callable."""
    if handler is None:
        raise ValueError("handler is required")
    return task_changed(handler)


def unsubscribe(unsubscribe_callable):
    """Remove a previously registered handler and return True if it existed."""
    if unsubscribe_callable is None:
        return False
    return unsubscribe_callable()


def emit_task_change(task, handler=None):
    """Notify all registered handlers about a change to the given task."""
    if handler is not None:
        handler(task)
    return task


class TaskEventBus:
    """A minimal event bus for task-change notifications."""

    def __init__(self):
        self._handlers = []

    def subscribe(self, handler):
        if not callable(handler):
            raise TypeError("handler must be callable")
        self._handlers.append(handler)
        return lambda: self._unsubscribe(handler)

    def unsubscribe(self, handler):
        self._handlers.remove(handler)

    def __call__(self, handler):
        return self.subscribe(handler)

    def emit(self, task):
        handlers = list(self._handlers)
        for handler in handlers:
            handler(task)

    def clear(self):
        self._handlers.clear()


def create_task_event_bus():
    return TaskEventBus()
