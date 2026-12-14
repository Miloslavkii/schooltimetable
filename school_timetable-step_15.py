# === Stage 15: Постраничный вывод ===
# Project: SchoolTimetable
import math


class Page:
    def __init__(self, page: int, page_size: int, total: int, items):
        if page < 1:
            page = 1
        if page_size < 1:
            page_size = 1
        self.page = page
        self.page_size = page_size
        self.total = max(total, 0)
        self.items = items

    @property
    def total_pages(self):
        if self.total <= 0:
            return 0
        return math.ceil(self.total / self.page_size)

    @property
    def has_next(self):
        return self.page < self.total_pages

    @property
    def has_prev(self):
        return self.page > 1

    @property
    def start_index(self):
        return (self.page - 1) * self.page_size

    @property
    def end_index(self):
        return min(self.start_index + self.page_size, self.total)

    @property
    def current_page_size(self):
        start = self.start_index
        end = self.end_index
        return end - start


def paginate(items, page=1, page_size=20):
    total = len(items)
    if page < 1:
        page = 1
    if page_size < 1:
        page_size = 1
    start = (page - 1) * page_size
    end = min(start + page_size, total)
    return Page(page, page_size, total, items[start:end])
