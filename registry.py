from __future__ import annotations

from contracts import ContractViolationError, TaskSource
from models import Task, TaskQueue


class TaskSourceRegistry:
    """Реестр источников задач (Лаб 1).

    Собирает задачи из всех зарегистрированных источников
    и помещает их в единую TaskQueue (Лаб 3).
    """

    def __init__(self) -> None:
        self._sources: list[TaskSource] = []

    def register(self, source: object) -> None:
        if not isinstance(source, TaskSource):
            raise ContractViolationError(
                f"Объект {type(source).__name__!r} не реализует контракт TaskSource. "
                "Необходим метод get_tasks() -> list[Task]."
            )
        self._sources.append(source)  # type: ignore[arg-type]

    def collect_into_queue(self) -> TaskQueue:
        tasks: list[Task] = []
        for source in self._sources:
            tasks.extend(source.get_tasks())
        return TaskQueue(tasks)
