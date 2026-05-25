from __future__ import annotations

from datetime import datetime

from exceptions import (
    InvalidCreatedAtError,
    InvalidPriorityError,
    InvalidStatusError,
)


class PriorityField:
    def __init__(self, storage_name: str) -> None:
        self.storage_name = storage_name

    def __get__(self, instance: object, owner: type | None = None) -> "int | PriorityField":
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance: object, value: object) -> None:
        if not isinstance(value, int) or not 1 <= value <= 3:
            raise InvalidPriorityError("Priority must be an integer from 1 to 3.")
        setattr(instance, self.storage_name, value)


class StatusField:
    ALLOWED_STATUSES = {"new", "in_progress", "done"}

    def __init__(self, storage_name: str) -> None:
        self.storage_name = storage_name

    def __get__(self, instance: object, owner: type | None = None) -> "str | StatusField":
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance: object, value: object) -> None:
        if not isinstance(value, str) or value not in self.ALLOWED_STATUSES:
            raise InvalidStatusError("Status must be one of: new, in_progress, done.")
        setattr(instance, self.storage_name, value)


class DateTimeField:
    def __init__(self, storage_name: str) -> None:
        self.storage_name = storage_name

    def __get__(self, instance: object, owner: type | None = None) -> "datetime | DateTimeField":
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance: object, value: object) -> None:
        if not isinstance(value, datetime):
            raise InvalidCreatedAtError("created_at must be a datetime instance.")
        setattr(instance, self.storage_name, value)
