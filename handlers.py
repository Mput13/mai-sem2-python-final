import asyncio
import logging

from models import Task

logger = logging.getLogger(__name__)

_PROCESSING_TIME = {1: 0.6, 2: 0.3, 3: 0.1}


class TaskWorker:
    """Асинхронный обработчик задачи (Лаб 4)."""

    async def handle(self, task: Task) -> None:
        task.status = "in_progress"
        logger.info("[%s] начата обработка (приоритет=%d)", task.id, task.priority)
        await asyncio.sleep(_PROCESSING_TIME[task.priority])
        task.status = "done"
        logger.info("[%s] завершена", task.id)
