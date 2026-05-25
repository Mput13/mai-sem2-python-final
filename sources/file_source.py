from __future__ import annotations

from datetime import datetime

from models import Task


class FileTaskSource:
    """Читает задачи из текстового файла (формат: id|описание|приоритет)."""

    def __init__(self, path: str) -> None:
        self.path = path

    def get_tasks(self) -> list[Task]:
        tasks: list[Task] = []
        with open(self.path, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split("|")
                task_id = parts[0].strip()
                description = parts[1].strip() if len(parts) > 1 else task_id
                priority = int(parts[2].strip()) if len(parts) > 2 else 2
                tasks.append(
                    Task(
                        task_id=task_id,
                        description=description,
                        priority=priority,
                        status="new",
                        created_at=datetime.now(),
                    )
                )
        return tasks
