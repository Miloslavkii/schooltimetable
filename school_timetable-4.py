# === Stage 4: Редактирование записей ===
# Project: SchoolTimetable
from dataclasses import dataclass, field, fields
from datetime import datetime


def get_allowed_fields():
    allowed = set(f.name for f in fields(Lesson))
    return allowed


@dataclass
class Lesson:
    subject: str
    grade: str
    room: str
    teacher: str


def validate_lesson(lesson: Lesson) -> bool:
    allowed = get_allowed_fields()
    changed = [
        f.name
        for f in fields(lesson)
        if f.name in allowed and lesson.__dict__.get(f.name) is not None
    ]
    return all(changed)


def edit_lesson(lesson: Lesson, changes: dict) -> tuple:
    valid_changes = {k: v for k, v in changes.items() if k in get_allowed_fields()}
    if not valid_changes:
        return lesson, None
    for key, value in valid_changes.items():
        setattr(lesson, key, value)
    return lesson, valid_changes


def get_lesson_by_id(lessons: list, lesson_id: int) -> tuple:
    for lesson in lessons:
        if getattr(lesson, "id", None) == lesson_id:
            return lesson, None
    return None, f"Урок с идентификатором {lesson_id} не найден"


def main():
    lessons = [Lesson(subject="Математика", grade="9А", room="101", teacher="Иванов")]
    lesson, error = get_lesson_by_id(lessons, 1)
    if error:
        print(error)
        return
    lesson, changes = edit_lesson(lesson, {"subject": "Физика", "room": "102"})
    if changes:
        print("Изменения применены:", changes)
        print("Обновлённый урок:", lesson)
    else:
        print("Нет допустимых изменений")


if __name__ == "__main__":
    main()
