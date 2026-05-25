from __future__ import annotations

from typing import Protocol, runtime_checkable

from models import Task


@runtime_checkable
class TaskSource(Protocol):
    """Контракт источника задач (Лаб 1)."""

    def get_tasks(self) -> list[Task]: ...


@runtime_checkable
class TaskHandler(Protocol):
    """Контракт обработчика задач (Лаб 4)."""

    async def handle(self, task: Task) -> None: ...


class ContractViolationError(TypeError):
    pass
