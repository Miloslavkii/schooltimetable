# === Stage 6: Связанная сущность ===
# Project: SchoolTimetable
from dataclasses import dataclass, field
from datetime import datetime
from typing import List, Optional

from timetable_entities import Lesson


@dataclass
class Substitution:
    lesson_id: int
    teacher_name: str
    date: datetime
    reason: str = ""

    def __post_init__(self):
        if self.date.tzinfo is None:
            self.date = datetime.combine(
                self.date.date(), self.date.time(), tzinfo=None
            )

    @property
    def display_date(self) -> str:
        return self.date.strftime("%d.%m.%Y")


class SubstitutionManager:
    def __init__(self):
        self._substitutions: List[Substitution] = []

    def add_substitution(self, lesson_id: int, teacher_name: str, date: datetime,
                         reason: str = "") -> Substitution:
        substitution = Substitution(
            lesson_id=lesson_id,
            teacher_name=teacher_name,
            date=date,
            reason=reason,
        )
        self._substitutions.append(substitution)
        return substitution

    def get_substitutions(self, lesson_id: Optional[int] = None) -> List[Substitution]:
        if lesson_id is None:
            return list(self._substitutions)
        return [
            substitution
            for substitution in self._substitutions
            if substitution.lesson_id == lesson_id
        ]

    def find_substitution(self, lesson_id: int) -> Optional[Substitution]:
        for substitution in self._substitutions:
            if substitution.lesson_id == lesson_id:
                return substitution
        return None

    def remove_substitution(self, lesson_id: int) -> bool:
        for index, substitution in enumerate(self._substitutions):
            if substitution.lesson_id == lesson_id:
                del self._substitutions[index]
                return True
        return False
