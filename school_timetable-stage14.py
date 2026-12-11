# === Stage 14: Группировка ===
# Project: SchoolTimetable
from collections import defaultdict


def group_lessons_by_class(lessons):
    grouped = defaultdict(list)
    for lesson in lessons:
        grouped[lesson["class"]].append(lesson)
    return grouped


def count_lessons_by_class(lessons):
    counts = defaultdict(int)
    for lesson in lessons:
        counts[lesson["class"]] += 1
    return dict(counts)


def print_report(lessons):
    grouped = group_lessons_by_class(lessons)
    counts = count_lessons_by_class(lessons)

    total = len(lessons)
    print(f"Всего уроков: {total}")
    print()

    for classroom in sorted(counts, key=counts.get, reverse=True):
        items = grouped[classroom]
        teachers = sorted({lesson["teacher"] for lesson in items})
        rooms = sorted({lesson["room"] for lesson in items})
        subjects = sorted({lesson["subject"] for lesson in items})

        print(f"Класс {classroom}: {counts[classroom]} уроков")
        print(f"  Предметы: {', '.join(subjects)}")
        print(f"  Учителя:  {', '.join(teachers)}")
        print(f"  Кабинеты: {', '.join(rooms)}")
        print()
