# Library system project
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
        self.books = [
            b for b in self.books
            if b.isbn != isbn
        ]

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

    def __str__(self):
        return (
            f"{self.name}: "
            f"{len(self)} books"
        )


# Demo
lib = Library("City Library")
lib.add_book(
    Book("Python Crash Course",
         "Eric Matthes", "001")
)
lib.add_book(
    Book("Fluent Python",
         "Luciano Ramalho", "002")
)
lib.add_book(
    Book("Python Cookbook",
         "David Beazley", "003")
)

print(lib)
print()

results = lib.search_title("python")
for book in results:
    print(f"  {book}")
