from __future__ import annotations

from collections.abc import Iterator
from datetime import datetime

from descriptors import DateTimeField, PriorityField, StatusField
from exceptions import InvalidDescriptionError, InvalidTaskIdError


class Task:
    """Доменная модель задачи с дескрипторами-валидаторами (Лаб 2)."""

    priority = PriorityField("_priority")
    status = StatusField("_status")
    created_at = DateTimeField("_created_at")

    def __init__(
        self,
        task_id: str,
        description: str,
        priority: int,
        status: str,
        created_at: datetime,
    ) -> None:
        self.id = task_id
        self.description = description
        self.priority = priority
        self.status = status
        self.created_at = created_at

    @property
    def id(self) -> str:
        return self._id

    @id.setter
    def id(self, value: object) -> None:
        if not isinstance(value, str) or not value.strip():
            raise InvalidTaskIdError("Value must be a non-empty string.")
        self._id = value

    @property
    def description(self) -> str:
        return self._description

    @description.setter
    def description(self, value: object) -> None:
        if not isinstance(value, str) or not value.strip():
            raise InvalidDescriptionError("Value must be a non-empty string.")
        self._description = value

    @property
    def is_ready(self) -> bool:
        return self.status == "new" and self.priority == 3

    def __repr__(self) -> str:
        return (
            f"Task(id={self.id!r}, priority={self.priority}, "
            f"status={self.status!r}, desc={self.description!r})"
        )


class TaskQueueIterator:
    """Кастомный итератор по очереди задач (Лаб 3)."""

    def __init__(self, tasks: list[Task]) -> None:
        self._tasks = tasks
        self._index = 0

    def __iter__(self) -> "TaskQueueIterator":
        return self

    def __next__(self) -> Task:
        if self._index >= len(self._tasks):
            raise StopIteration
        task = self._tasks[self._index]
        self._index += 1
        return task


class TaskQueue:
    """Очередь задач с кастомным итератором и генераторами-фильтрами (Лаб 3)."""

    def __init__(self, tasks: list[Task] | None = None) -> None:
        self._tasks: list[Task] = list(tasks) if tasks is not None else []

    def add_task(self, task: Task) -> None:
        self._tasks.append(task)

    def __iter__(self) -> TaskQueueIterator:
        return TaskQueueIterator(self._tasks)

    def __len__(self) -> int:
        return len(self._tasks)

    def filter_by_status(self, status: str) -> Iterator[Task]:
        for task in self:
            if task.status == status:
                yield task

    def filter_by_priority(self, priority: int) -> Iterator[Task]:
        for task in self:
            if task.priority == priority:
                yield task
