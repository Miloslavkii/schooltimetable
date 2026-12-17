# === Stage 16: Слияние записей ===
# Project: SchoolTimetable
def merge_records(record_a, record_b, field_selector):
    if field_selector(record_a) == field_selector(record_b):
        return record_a
    return record_b

def merge_subject(record_a, record_b):
    return record_a.get('subject', '') or record_b.get('subject', '')

def merge_class(record_a, record_b):
    return record_a.get('class', '') or record_b.get('class', '')

def merge_room(record_a, record_b):
    return record_a.get('room', '') or record_b.get('room', '')

def merge_teacher(record_a, record_b):
    return record_a.get('teacher', '') or record_b.get('teacher', '')

def merge_lesson(record_a, record_b):
    merged = dict(record_a)
    merged['subject'] = merge_subject(record_a, record_b)
    merged['class'] = merge_class(record_a, record_b)
    merged['room'] = merge_room(record_a, record_b)
    merged['teacher'] = merge_teacher(record_a, record_b)
    return merged

def merge_records_by_field(records, field):
    if not records:
        return None
    winner = records[0]
    for record in records[1:]:
        winner = merge_lesson(winner, record)
    return winner

def merge_two_lessons(record_a, record_b):
    return merge_lesson(record_a, record_b)

if __name__ == '__main__':
    lesson_a = {'subject': 'Математика', 'class': '5А', 'room': '101', 'teacher': 'Иванов'}
    lesson_b = {'subject': 'Физика', 'class': '5А', 'room': '102', 'teacher': 'Петров'}
    merged = merge_two_lessons(lesson_a, lesson_b)
    print(merged)
