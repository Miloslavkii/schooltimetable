# === Stage 18: Смена статуса ===
# Project: SchoolTimetable
from enum import Enum


class LessonStatus(Enum):
    SCHEDULED = "scheduled"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"
    RESCHEDULED = "rescheduled"
    DEFERRED = "deferred"


ALLOWED_TRANSITIONS = {
    LessonStatus.SCHEDULED: {
        LessonStatus.IN_PROGRESS,
        LessonStatus.COMPLETED,
        LessonStatus.CANCELLED,
        LessonStatus.DEFERRED,
    },
    LessonStatus.IN_PROGRESS: {
        LessonStatus.COMPLETED,
        LessonStatus.CANCELLED,
        LessonStatus.DEFERRED,
    },
    LessonStatus.COMPLETED: set(),
    LessonStatus.CANCELLED: {
        LessonStatus.DEFERRED,
        LessonStatus.RESCHEDULED,
    },
    LessonStatus.DEFERRED: {
        LessonStatus.SCHEDULED,
        LessonStatus.RESCHEDULED,
        LessonStatus.IN_PROGRESS,
    },
    LessonStatus.RESCHEDULED: {
        LessonStatus.SCHEDULED,
        LessonStatus.IN_PROGRESS,
        LessonStatus.COMPLETED,
        LessonStatus.CANCELLED,
    },
}


class LessonStatusError(Exception):
    pass


class Lesson:
    def __init__(self, subject, classroom, teacher):
        self.subject = subject
        self.classroom = classroom
        self.teacher = teacher
        self.status = LessonStatus.SCHEDULED
        self.history = []

    def set_status(self, new_status, reason):
        allowed = ALLOWED_TRANSITIONS.get(self.status, set())
        if new_status not in allowed:
            raise LessonStatusError(
                f"Нельзя перейти из статуса {self.status.value} "
                f"в {new_status.value}"
            )
        self.status = new_status
        self.history.append({
            "from": self.status.value,
            "to": new_status.value,
            "reason": reason,
        })

    def __repr__(self):
        return (
            f"Lesson(subject={self.subject!r}, "
            f"classroom={self.classroom!r}, "
            f"teacher={self.teacher!r}, "
            f"status={self.status.value!r})"
        )


if __name__ == "__main__":
    lesson = Lesson("Математика", "5А", "Иванов")
    print(lesson)
    lesson.set_status(LessonStatus.IN_PROGRESS, "Начало урока")
    print(lesson)
    lesson.set_status(LessonStatus.COMPLETED, "Урок окончен")
    print(lesson)
    try:
        lesson.set_status(LessonStatus.CANCELLED, "Попытка отмены")
    except LessonStatusError as exc:
        print(exc)
    print("История:", lesson.history)
