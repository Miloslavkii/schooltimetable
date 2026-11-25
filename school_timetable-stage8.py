# === Stage 8: Генерация идентификаторов ===
# Project: SchoolTimetable
import uuid
from datetime import datetime


PROJECT_PREFIX = "schooltimetable"


def generate_unique_id() -> str:
    """Создаёт уникальный идентификатор с префиксом проекта и проверкой коллизий."""
    while True:
        candidate = f"{PROJECT_PREFIX}-{uuid.uuid4().hex}"
        if not _is_duplicate(candidate):
            return candidate


def _is_duplicate(candidate: str) -> bool:
    """Проверяет, не существует ли уже идентификатор такого же значения."""
    try:
        with open(_ids_file(), "r", encoding="utf-8") as file:
            return candidate in file.read().splitlines()
    except FileNotFoundError:
        return False


def _ids_file() -> str:
    """Путь к файлу, где хранятся ранее сгенерированные идентификаторы."""
    return f"{PROJECT_PREFIX}_ids.txt"


def register_id(candidate: str) -> None:
    """Добавляет идентификатор в файл, чтобы исключить повторное использование."""
    try:
        with open(_ids_file(), "a", encoding="utf-8") as file:
            file.write(candidate + "\n")
    except OSError:
        pass


def get_generated_ids() -> list:
    """Возвращает список всех ранее сгенерированных идентификаторов."""
    try:
        with open(_ids_file(), "r", encoding="utf-8") as file:
            return [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        return []
