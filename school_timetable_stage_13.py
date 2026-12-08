# === Stage 13: Теги ===
# Project: SchoolTimetable
import re

class TagError(ValueError):
    pass

def normalize_tag(tag):
    tag = tag.strip().lower()
    if not tag:
        raise TagError("Тег не может быть пустым")
    return re.sub(r"[^a-z0-9а-яё]", " ", tag).strip()

class Lesson:
    def __init__(self, subject, classroom, teacher, **tags):
        self.subject = subject
        self.classroom = classroom
        self.teacher = teacher
        self.tags = {normalize_tag(t): True for t in tags.values()}

    def add_tag(self, tag):
        tag = normalize_tag(tag)
        if tag in self.tags:
            return
        self.tags[tag] = True

    def remove_tag(self, tag):
        tag = normalize_tag(tag)
        if tag not in self.tags:
            raise TagError(f"Тег '{tag}' отсутствует у урока")
        del self.tags[tag]

    def has_tag(self, tag):
        return normalize_tag(tag) in self.tags

    def find_by_tag(self, tag):
        return normalize_tag(tag) in self.tags

    def __str__(self):
        t = ", ".join(sorted(self.tags))
        return f"Урок: {self.subject} (класс {self.classroom}, учитель {self.teacher}) [{t}]"
