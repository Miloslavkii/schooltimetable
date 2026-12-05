# === Stage 12: Поиск по нескольким словам ===
# Project: SchoolTimetable
def _tokenize(query):
    return [t for t in query.replace("-", " - ").split() if t]


def _matches(entity, wanted, excluded):
    words = wanted + excluded
    text = " ".join(
        [entity.subject, entity.class_name, entity.room, entity.teacher]
    ).lower()
    for word in words:
        if word not in text:
            return False
    return True


class Lesson:
    def __init__(self, subject, klass, room, teacher):
        self.subject = subject
        self.class_name = klass
        self.room = room
        self.teacher = teacher


def search_lessons(lessons, query):
    wanted = []
    excluded = []
    for token in _tokenize(query):
        if token.startswith("-"):
            excluded.append(token[1:].strip())
        else:
            wanted.append(token.strip())

    wanted = [w for w in wanted if w]
    excluded = [e for e in excluded if e]

    if not wanted and not excluded:
        return list(lessons)

    return [
        lesson for lesson in lessons if _matches(lesson, wanted, excluded)
    ]


if __name__ == "__main__":
    sample = [
        Lesson("Математика", "9А", "101", "Иванов"),
        Lesson("Физика", "9А", "205", "Петров"),
        Lesson("Математика", "10Б", "101", "Иванов"),
        Lesson("История", "8В", "302", "Сидоров"),
    ]

    print("Все уроки:")
    for lesson in search_lessons(sample, ""):
        print(" ", lesson.subject, lesson.class_name, lesson.room, lesson.teacher)

    print("Математика:")
    for lesson in search_lessons(sample, "Математика"):
        print(" ", lesson.subject, lesson.class_name, lesson.room, lesson.teacher)

    print("Математика и Иванов:")
    for lesson in search_lessons(sample, "Математика Иванов"):
        print(" ", lesson.subject, lesson.class_name, lesson.room, lesson.teacher)

    print("Математика, исключить Иванов:")
    for lesson in search_lessons(sample, "Математика -Иванов"):
        print(" ", lesson.subject, lesson.class_name, lesson.room, lesson.teacher)

    print("Математика, исключить Иванов и Петров:")
    for lesson in search_lessons(sample, "Математика -Иванов -Петров"):
        print(" ", lesson.subject, lesson.class_name, lesson.room, lesson.teacher)
