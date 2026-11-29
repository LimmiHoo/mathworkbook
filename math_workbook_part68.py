# === Stage 68: Тесты импорта и экспорта ===
# Project: MathWorkbook
import csv
import json
import io
from typing import List, Dict, Any


def export_tasks_json(tasks: List[Dict[str, Any]]) -> str:
    return json.dumps(tasks, indent=2, ensure_ascii=False)


def import_tasks_json(text: str) -> List[Dict[str, Any]]:
    return json.loads(text)


def export_tasks_csv(tasks: List[Dict[str, Any]]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(tasks[0].keys()))
    writer.writeheader()
    for task in tasks:
        writer.writerow(task)
    return buffer.getvalue()


def import_tasks_csv(text: str) -> List[Dict[str, Any]]:
    buffer = io.StringIO(text)
    reader = csv.DictReader(buffer)
    return list(reader)
