from __future__ import annotations

import asyncio
import logging

from contracts import ContractViolationError, TaskHandler
from models import Task

logger = logging.getLogger(__name__)


class AsyncTaskExecutor:
    """Асинхронный исполнитель задач через asyncio.Queue (Лаб 4).

    Используется как async-контекстный менеджер: дожидается завершения
    всех задач при выходе из блока async with.
    """

    def __init__(self, handler: TaskHandler) -> None:
        if not isinstance(handler, TaskHandler):
            raise ContractViolationError(
                f"Объект {type(handler).__name__!r} не реализует контракт TaskHandler."
            )
        self._handler = handler
        self._queue: asyncio.Queue[Task] = asyncio.Queue()

    async def __aenter__(self) -> "AsyncTaskExecutor":
        logger.info("AsyncTaskExecutor запущен")
        return self

    async def __aexit__(self, *_: object) -> None:
        await self._queue.join()
        logger.info("AsyncTaskExecutor завершён")

    async def submit(self, task: Task) -> None:
        await self._queue.put(task)

    async def run(self) -> None:
        while not self._queue.empty():
            task = await self._queue.get()
            try:
                await self._handler.handle(task)
            except Exception as exc:
                logger.error("Task %s failed: %s", task.id, exc)
            finally:
                self._queue.task_done()
