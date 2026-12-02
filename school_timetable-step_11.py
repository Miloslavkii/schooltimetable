# === Stage 11: Текстовый поиск ===
# Project: SchoolTimetable
def search_lessons(lessons, query):
    query = query.strip().lower()
    results = []
    for lesson in lessons:
        fields = {
            'subject': lesson.subject,
            'class': lesson.class_name,
            'room': lesson.room,
            'teacher': lesson.teacher,
        }
        if any(query in value.lower() for value in fields.values()):
            results.append((lesson, fields))
    return results


def highlight_line(line, query):
    query = query.strip().lower()
    if not query:
        return line
    parts = []
    for match_start, match_end in _find_matches(line, query):
        parts.append(_wrap(line[match_start:match_end], match_start, match_end))
    return ''.join(parts)


def _find_matches(line, query):
    line_lower = line.lower()
    matches = []
    start = 0
    while True:
        index = line_lower.find(query, start)
        if index == -1:
            break
        matches.append((index, index + len(query)))
        start = index + 1
    return matches


def _wrap(text, match_start, match_end):
    prefix = text[:match_start]
    suffix = text[match_end:]
    if match_start > 0 and match_end < len(text):
        return prefix + '\033[1m' + text[match_start:match_end] + '\033[0m' + suffix
    return text


def format_search_result(lesson, fields):
    return ' '.join([
        'Предмет: ' + fields['subject'],
        'Класс: ' + fields['class'],
        'Кабинет: ' + fields['room'],
        'Учитель: ' + fields['teacher'],
    ])


def search_lessons_display(lessons, query):
    query = query.strip().lower()
    results = search_lessons(lessons, query)
    print('Поиск: ' + query)
    if not results:
        print('Ничего не найдено.')
        return
    for lesson, fields in results:
        line = format_search_result(lesson, fields)
        highlighted = highlight_line(line, query)
        print(highlighted)
        print()


if __name__ == '__main__':
    lessons = [
        {'subject': 'Математика', 'class': '5А', 'room': '101', 'teacher': 'Иванов'},
        {'subject': 'Физика', 'class': '7Б', 'room': '205', 'teacher': 'Петров'},
        {'subject': 'Биология', 'class': '9А', 'room': '310', 'teacher': 'Сидоров'},
    ]
    search_lessons_display(lessons, 'матем')
