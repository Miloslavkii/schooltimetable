# === Stage 20: Просмотр истории ===
# Project: SchoolTimetable
from datetime import datetime


class LessonHistoryView:
    def __init__(self, lesson):
        self.lesson = lesson

    def _format_fields(self):
        subject = self.lesson.get("subject", "—")
        grade = self.lesson.get("grade", "—")
        classroom = self.lesson.get("classroom", "—")
        teacher = self.lesson.get("teacher", "—")
        return f"{subject} · {grade} · {classroom} · {teacher}"

    def compact(self):
        subject = self.lesson.get("subject", "—")
        grade = self.lesson.get("grade", "—")
        classroom = self.lesson.get("classroom", "—")
        teacher = self.lesson.get("teacher", "—")
        start = self.lesson.get("start", "—")
        end = self.lesson.get("end", "—")
        date = self.lesson.get("date", "—")
        header = f"{date} · {start}–{end} · {grade} {classroom}"
        return f"[{header}] {subject} · {teacher}"

    def compact_with_time(self):
        subject = self.lesson.get("subject", "—")
        grade = self.lesson.get("grade", "—")
        classroom = self.lesson.get("classroom", "—")
        teacher = self.lesson.get("teacher", "—")
        start = self.lesson.get("start", "—")
        end = self.lesson.get("end", "—")
        date = self.lesson.get("date", "—")
        line = f"{date} · {start}–{end} · {grade} · {classroom} · {subject} · {teacher}"
        return line


def format_lesson_history(lesson, style="compact"):
    view = LessonHistoryView(lesson)
    if style == "compact_with_time":
        return view.compact_with_time()
    return view.compact()


def render_history_log(lessons, style="compact"):
    if not lessons:
        return "История пуста."
    lines = [f"История уроков ({len(lessons)} записей):"]
    for index, lesson in enumerate(lessons, start=1):
        lines.append(f"{index}. {format_lesson_history(lesson, style)}")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = {
        "date": "2024-05-10",
        "start": "08:30",
        "end": "09:15",
        "grade": "9А",
        "classroom": "305",
        "subject": "Математика",
        "teacher": "Иванова Е. В.",
    }
    print(format_lesson_history(sample, style="compact"))
    print()
    print(format_lesson_history(sample, style="compact_with_time"))
    print()
    print(render_history_log([sample]))
