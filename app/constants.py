from enum import StrEnum


class ErrorMessage(StrEnum):
    PROJECT_NAME_EXISTS = "Проект с таким именем уже существует!"
    PROJECT_NOT_FOUND = "Целевой проект не найден!"
    PROJECT_CLOSED = "Закрытый проект нельзя редактировать!"
    INVALID_FULL_AMOUNT = (
        "Нельзя установить значение full_amount "
        "меньше уже вложенной суммы."
    )
    PROJECT_HAS_INVESTMENTS = (
        "В проект были внесены средства, не подлежит удалению!"
    )


# Ограничения для CharityProject
PROJECT_NAME_MAX_LENGTH = 100
PROJECT_NAME_MIN_LENGTH = 5
PROJECT_DESCRIPTION_MIN_LENGTH = 10