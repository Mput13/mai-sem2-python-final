class TaskError(Exception):
    """Базовое исключение доменной модели задачи."""


class TaskValidationError(TaskError):
    """Нарушение правил валидации данных задачи."""


class InvalidTaskIdError(TaskValidationError):
    pass


class InvalidDescriptionError(TaskValidationError):
    pass


class InvalidPriorityError(TaskValidationError):
    pass


class InvalidStatusError(TaskValidationError):
    pass


class InvalidCreatedAtError(TaskValidationError):
    pass
