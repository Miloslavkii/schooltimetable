# === Stage 9: Фильтрация записей ===
# Project: SchoolTimetable
from datetime import date, datetime


class Lesson:
    def __init__(self, subject, classroom, room, teacher, start_date):
        self.subject = subject
        self.classroom = classroom
        self.room = room
        self.teacher = teacher
        self.start_date = start_date


def filter_lessons_by_class(lessons, classroom):
    return [lesson for lesson in lessons if lesson.classroom == classroom]


def filter_lessons_by_date_range(lessons, start_date, end_date):
    start = datetime.strptime(start_date, "%Y-%m-%d").date()
    end = datetime.strptime(end_date, "%Y-%m-%d").date()
    return [
        lesson for lesson in lessons
        if start <= lesson.start_date <= end
    ]


def filter_lessons(lessons, classroom=None, start_date=None, end_date=None):
    filtered = lessons
    if classroom is not None:
        filtered = filter_lessons_by_class(filtered, classroom)
    if start_date is not None and end_date is not None:
        filtered = filter_lessons_by_date_range(filtered, start_date, end_date)
    return filtered


def main():
    lessons = [
        Lesson("Math", "5A", "101", "Ivanov", "2024-09-02"),
        Lesson("Physics", "5A", "102", "Petrov", "2024-09-05"),
        Lesson("Math", "6B", "103", "Sidorov", "2024-09-03"),
        Lesson("Chemistry", "5A", "104", "Kuznetsov", "2024-09-08"),
    ]

    print("Все уроки:")
    for lesson in lessons:
        print(f"  {lesson.subject} | {lesson.classroom} | {lesson.start_date} | {lesson.room} | {lesson.teacher}")

    print("\nУроки для 5A:")
    for lesson in filter_lessons(lessons, classroom="5A"):
        print(f"  {lesson.subject} | {lesson.classroom} | {lesson.start_date} | {lesson.room} | {lesson.teacher}")

    print("\nУроки 5A с 02.09.2024 по 05.09.2024:")
    for lesson in filter_lessons(lessons, classroom="5A", start_date="2024-09-02", end_date="2024-09-05"):
        print(f"  {lesson.subject} | {lesson.classroom} | {lesson.start_date} | {lesson.room} | {lesson.teacher}")

    print("\nУроки 6B:")
    for lesson in filter_lessons(lessons, classroom="6B"):
        print(f"  {lesson.subject} | {lesson.classroom} | {lesson.start_date} | {lesson.room} | {lesson.teacher}")


if __name__ == "__main__":
    main()
