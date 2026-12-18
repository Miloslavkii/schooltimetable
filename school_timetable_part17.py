# === Stage 17: Статусы записей ===
# Project: SchoolTimetable
from enum import Enum


class LessonStatus(str, Enum):
    """Статусы жизненного цикла урока."""

    PLANNED = "planned"
    APPROVED = "approved"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"

    def __str__(self):
        return self.value


class TransitionRule:
    """Допустимый переход между статусами урока."""

    def __init__(self, from_status, to_status, label):
        self.from_status = from_status
        self.to_status = to_status
        self.label = label

    @property
    def allowed(self):
        return (self.from_status, self.to_status)


PLANNED_TO_APPROVED = TransitionRule(
    LessonStatus.PLANNED, LessonStatus.APPROVED, "Утвердить"
)
PLANNED_TO_CANCELLED = TransitionRule(
    LessonStatus.PLANNED, LessonStatus.CANCELLED, "Отменить"
)
APPROVED_TO_IN_PROGRESS = TransitionRule(
    LessonStatus.APPROVED, LessonStatus.IN_PROGRESS, "Начать"
)
IN_PROGRESS_TO_COMPLETED = TransitionRule(
    LessonStatus.IN_PROGRESS, LessonStatus.COMPLETED, "Завершить"
)
IN_PROGRESS_TO_CANCELLED = TransitionRule(
    LessonStatus.IN_PROGRESS, LessonStatus.CANCELLED, "Отменить"
)
APPROVED_TO_CANCELLED = TransitionRule(
    LessonStatus.APPROVED, LessonStatus.CANCELLED, "Отменить"
)

ALLOWED_TRANSITIONS = [
    PLANNED_TO_APPROVED,
    PLANNED_TO_CANCELLED,
    APPROVED_TO_IN_PROGRESS,
    APPROVED_TO_CANCELLED,
    IN_PROGRESS_TO_COMPLETED,
    IN_PROGRESS_TO_CANCELLED,
]
