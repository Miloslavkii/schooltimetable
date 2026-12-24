# === Stage 19: История изменений ===
# Project: SchoolTimetable
from datetime import datetime


class LessonChange:
    def __init__(self, field, value):
        self.field = field
        self.value = value
        self.timestamp = datetime.now()

    def __repr__(self):
        return f"LessonChange(field={self.field!r}, value={self.value!r}, timestamp={self.timestamp.isoformat()})"


class Lesson:
    def __init__(self, subject, classroom, teacher, classroom_number=""):
        self.subject = subject
        self.classroom = classroom
        self.teacher = teacher
        self.classroom_number = classroom_number
        self.changes = []

    def __repr__(self):
        return (f"Lesson(subject={self.subject!r}, classroom={self.classroom!r}, "
                f"teacher={self.teacher!r}, classroom_number={self.classroom_number!r})")

    def update_subject(self, subject):
        self.changes.append(LessonChange("subject", subject))
        self.subject = subject

    def update_classroom(self, classroom):
        self.changes.append(LessonChange("classroom", classroom))
        self.classroom = classroom

    def update_teacher(self, teacher):
        self.changes.append(LessonChange("teacher", teacher))
        self.teacher = teacher

    def update_classroom_number(self, classroom_number):
        self.changes.append(LessonChange("classroom_number", classroom_number))
        self.classroom_number = classroom_number

    def summary(self):
        return "; ".join(
            f"{change.field}: {change.value} ({change.timestamp.strftime('%Y-%m-%d %H:%M:%S')})"
            for change in self.changes
        )
