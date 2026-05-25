from __future__ import annotations

from datetime import datetime

from models import Task


class ApiTaskSource:
    """Имитирует получение задач из внешнего API."""

    def __init__(
        self,
        base_url: str = "https://api.example.com/tasks",
        response_data: list[dict] | None = None,
    ) -> None:
        self.base_url = base_url
        self._response_data = response_data if response_data is not None else []

    def get_tasks(self) -> list[Task]:
        tasks: list[Task] = []
        for item in self._response_data:
            tasks.append(
                Task(
                    task_id=item["id"],
                    description=item.get("description", item["id"]),
                    priority=item.get("priority", 2),
                    status=item.get("status", "new"),
                    created_at=datetime.fromisoformat(item["created_at"])
                    if "created_at" in item
                    else datetime.now(),
                )
            )
        return tasks
