# === Stage 5: Удаление и восстановление ===
# Project: SchoolTimetable
import datetime


class Lesson:
    def __init__(self, subject, classroom, teacher, lesson_id):
        self.subject = subject
        self.classroom = classroom
        self.teacher = teacher
        self.lesson_id = lesson_id
        self.created_at = datetime.datetime.now()
        self.is_deleted = False


class LessonRepository:
    def __init__(self):
        self._lessons = {}

    def _get_lesson(self, lesson_id):
        lesson = self._lessons.get(lesson_id)
        if lesson is None or lesson.is_deleted:
            raise KeyError(f"Урок {lesson_id} не найден")
        return lesson

    def _remove_lesson(self, lesson_id):
        lesson = self._get_lesson(lesson_id)
        lesson.is_deleted = True
        self._lessons.pop(lesson_id, None)

    def add_lesson(self, lesson):
        self._lessons[lesson.lesson_id] = lesson

    def find_lesson(self, lesson_id):
        return self._get_lesson(lesson_id)

    def list_lessons(self):
        return [lesson for lesson in self._lessons.values() if not lesson.is_deleted]

    def list_deleted_lessons(self):
        return [lesson for lesson in self._lessons.values() if lesson.is_deleted]

    def restore_lesson(self, lesson_id):
        lesson = self._get_lesson(lesson_id)
        lesson.is_deleted = False


if __name__ == "__main__":
    repository = LessonRepository()

    lesson = Lesson("Математика", "5А", "Иванов", 1)
    repository.add_lesson(lesson)
    print(repository.list_lessons())

    repository._remove_lesson(1)
    print(repository.list_lessons())
    print(repository.list_deleted_lessons())

    repository.restore_lesson(1)
    print(repository.list_lessons())
    print(repository.list_deleted_lessons())
