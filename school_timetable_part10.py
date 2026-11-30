# === Stage 10: Сортировка записей ===
# Project: SchoolTimetable
from datetime import datetime


def sort_lessons_by_subject(records, reverse=False):
    return sorted(
        records,
        key=lambda record: (record["subject"], record["created_at"]),
        reverse=reverse,
    )


def sort_lessons_by_created_at(records, reverse=False):
    return sorted(
        records,
        key=lambda record: record["created_at"],
        reverse=reverse,
    )


def sort_lessons(
    records,
    by=None,
    reverse=False,
):
    if by == "subject":
        return sort_lessons_by_subject(records, reverse=reverse)
    if by == "created_at":
        return sort_lessons_by_created_at(records, reverse=reverse)
    raise ValueError("Неизвестный параметр сортировки")
