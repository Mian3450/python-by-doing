# Exercise 3: Library System
from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    isbn: str

    def __str__(self):
        return (
            f'"{self.title}" '
            f"by {self.author}"
        )


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, isbn):
        before = len(self.books)
        self.books = [
            b for b in self.books
            if b.isbn != isbn
        ]
        removed = (
            before - len(self.books)
        )
        return removed > 0

    def search_title(self, query):
        q = query.lower()
        return [
            b for b in self.books
            if q in b.title.lower()
        ]

    def search_author(self, query):
        q = query.lower()
        return [
            b for b in self.books
            if q in b.author.lower()
        ]

    def __len__(self):
        return len(self.books)


# Demo
lib = Library("City Library")
lib.add_book(
    Book("Python Basics", "A", "001")
)
lib.add_book(
    Book("Learn Python", "B", "002")
)
lib.add_book(
    Book("Java Primer", "C", "003")
)

print(f"Books: {len(lib)}")

found = lib.search_title("python")
for b in found:
    print(f"  {b}")

lib.remove_book("003")
print(f"After remove: {len(lib)}")
