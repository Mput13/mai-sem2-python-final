from __future__ import annotations

from collections.abc import Callable
from datetime import datetime

from models import Task


class GeneratorTaskSource:
    """Генерирует задачи программно, циклически распределяя приоритеты."""

    def __init__(
        self,
        count: int,
        factory: Callable[[int], Task] | None = None,
    ) -> None:
        if count < 0:
            raise ValueError("count не может быть отрицательным")
        self.count = count
        self.factory = factory

    def get_tasks(self) -> list[Task]:
        if self.factory:
            return [self.factory(i) for i in range(self.count)]

        priorities = [1, 2, 3]
        return [
            Task(
                task_id=f"gen-{i}",
                description=f"Сгенерированная задача #{i}",
                priority=priorities[i % 3],
                status="new",
                created_at=datetime.now(),
            )
            for i in range(self.count)
        ]
