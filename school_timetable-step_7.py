# === Stage 7: Связи между сущностями ===
# Project: SchoolTimetable
from datetime import datetime


class Lesson:
    def __init__(self, subject, grade, classroom, teacher):
        self.subject = subject
        self.grade = grade
        self.classroom = classroom
        self.teacher = teacher
        self.replacements = []


class Replacement:
    def __init__(self, teacher, date, time, reason):
        self.teacher = teacher
        self.date = date
        self.time = time
        self.reason = reason
        self.lesson = None


def get_replacements_for_lesson(lesson):
    if lesson is None:
        raise ValueError("Урок не может быть None")
    return list(lesson.replacements)


def validate_lesson_integrity(lesson):
    problems = []
    if lesson is None:
        problems.append("Урок не задан")
        return problems
    if not lesson.subject:
        problems.append("Отсутствует предмет")
    if not lesson.grade:
        problems.append("Отсутствует класс")
    if not lesson.classroom:
        problems.append("Отсутствует кабинет")
    if not lesson.teacher:
        problems.append("Отсутствует учитель")
    for replacement in lesson.replacements:
        if replacement is None:
            problems.append("Найдена замена без данных")
            continue
        if not replacement.teacher:
            problems.append("Замена имеет пустого учителя")
        if not isinstance(replacement.date, datetime):
            problems.append("Дата замены не является datetime")
        if not replacement.lesson:
            problems.append("Замена не связана с уроком")
    return problems


def add_replacement(lesson, replacement):
    if lesson is None:
        raise ValueError("Урок не может быть None")
    if replacement is None:
        raise ValueError("Замена не может быть None")
    if replacement.lesson is not None:
        raise ValueError("Замена уже привязана к другому уроку")
    lesson.replacements.append(replacement)
    replacement.lesson = lesson
    return replacement


def remove_replacement(lesson, replacement):
    if lesson is None or replacement is None:
        raise ValueError("Урок или замена не заданы")
    if replacement in lesson.replacements:
        lesson.replacements.remove(replacement)
        replacement.lesson = None
        return True
    return False


def has_conflicts(lesson):
    occupied = set()
    conflicts = []
    for replacement in lesson.replacements:
        if replacement is None:
            continue
        key = (replacement.date, replacement.time)
        if key in occupied:
            conflicts.append(replacement)
        occupied.add(key)
    return conflicts


def build_schedule(lesson):
    schedule = []
    for replacement in lesson.replacements:
        if replacement is None:
            continue
        entry = {
            "teacher": replacement.teacher,
            "date": replacement.date,
            "time": replacement.time,
            "reason": replacement.reason,
        }
        schedule.append(entry)
    return schedule
