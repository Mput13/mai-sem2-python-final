"""
Финальный проект: единый пайплайн обработки задач.

Поток данных:
  TaskSourceRegistry (Лаб 1)
      ↓  collect_into_queue()
  TaskQueue с TaskQueueIterator (Лаб 3)
      ↓  filter_by_priority / filter_by_status
  AsyncTaskExecutor + async with (Лаб 4)
      ↓  TaskWorker.handle(task)
  Task с дескрипторами-валидаторами (Лаб 2)  ← используется на каждом шаге
"""

import asyncio
import logging
import sys
import os

# Позволяем импортировать из корня проекта при запуске из любого места
sys.path.insert(0, os.path.dirname(__file__))

from contracts import ContractViolationError
from executor import AsyncTaskExecutor
from handlers import TaskWorker
from registry import TaskSourceRegistry
from sources.api_source import ApiTaskSource
from sources.file_source import FileTaskSource
from sources.generator_source import GeneratorTaskSource

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  %(levelname)-8s  %(message)s",
    datefmt="%H:%M:%S",
)


def _sep(title: str) -> None:
    print(f"\n{'─' * 60}")
    print(f"  {title}")
    print("─" * 60)


async def main() -> None:
    # ── Лаб 1: регистрируем источники ─────────────────────────────
    _sep("Лаб 1 — Реестр источников (TaskSourceRegistry)")

    registry = TaskSourceRegistry()
    registry.register(FileTaskSource("tasks.txt"))
    registry.register(GeneratorTaskSource(count=3))
    registry.register(ApiTaskSource(response_data=[
        {"id": "api-order-1", "description": "Обработать заказ #1001", "priority": 3},
        {"id": "api-notify-5", "description": "Уведомить пользователя #5",  "priority": 1},
    ]))

    print("Зарегистрированы источники: FileTaskSource, GeneratorTaskSource, ApiTaskSource")

    # Проверяем защиту контракта
    try:
        registry.register("не источник")
    except ContractViolationError as e:
        print(f"ContractViolationError (ожидаемо): {e}")

    # ── Лабы 1+3: собираем задачи в очередь ───────────────────────
    _sep("Лабы 1+3 — Сбор задач в TaskQueue")

    queue = registry.collect_into_queue()
    print(f"Всего задач в очереди: {len(queue)}")
    print()
    for task in queue:
        print(f"  {task}")

    # ── Лаб 3: фильтрация через генераторы ────────────────────────
    _sep("Лаб 3 — Фильтрация через генераторы")

    print("Задачи с приоритетом 3 (срочные):")
    for task in queue.filter_by_priority(3):
        print(f"  {task}")

    print("\nЗадачи со статусом 'new':")
    for task in queue.filter_by_status("new"):
        print(f"  {task.id:<18} приоритет={task.priority}")

    # ── Лаб 2: дескрипторы и валидация прямо на живых объектах ────
    _sep("Лаб 2 — Дескрипторы и исключения на Task")

    first = next(iter(queue))
    print(f"Задача: {first}")
    print(f"  is_ready = {first.is_ready}")

    print("\nПробуем выставить невалидные значения через дескрипторы:")
    from exceptions import InvalidPriorityError, InvalidStatusError
    for bad_priority in [0, 4, "высокий"]:
        try:
            first.priority = bad_priority  # type: ignore[assignment]
        except InvalidPriorityError as e:
            print(f"  priority={bad_priority!r:>10} → InvalidPriorityError: {e}")

    for bad_status in ["pending", 42]:
        try:
            first.status = bad_status  # type: ignore[assignment]
        except InvalidStatusError as e:
            print(f"  status={bad_status!r:>12} → InvalidStatusError: {e}")

    # ── Лаб 4: асинхронная обработка всей очереди ─────────────────
    _sep("Лаб 4 — AsyncTaskExecutor обрабатывает очередь")

    async with AsyncTaskExecutor(TaskWorker()) as executor:
        for task in queue:
            await executor.submit(task)
        await executor.run()

    # ── Итог ──────────────────────────────────────────────────────
    _sep("Итог — статусы всех задач после обработки")

    for task in queue:
        marker = "✓" if task.status == "done" else "?"
        print(f"  {marker}  {task.id:<20} приоритет={task.priority}  статус={task.status}")

    print()


if __name__ == "__main__":
    asyncio.run(main())
