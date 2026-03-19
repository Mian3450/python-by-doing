# Exercise 6: Library with borrowing
from dataclasses import dataclass, field
from datetime import date, timedelta
from collections import defaultdict


@dataclass
class Book:
    title: str
    author: str
    isbn: str
    borrowed_by: str = ""
    due_date: date = None
    waitlist: list = field(
        default_factory=list
    )

    def is_available(self):
        return not self.borrowed_by


class Library:
    LOAN_DAYS = 14
    LATE_FEE = 0.50  # per day

    def __init__(self, name):
        self.name = name
        self.books = {}

    def add_book(self, book):
        self.books[book.isbn] = book

    def borrow(self, isbn, person):
        book = self.books.get(isbn)
        if not book:
            print(f"ISBN {isbn} unknown")
            return False
        if not book.is_available():
            book.waitlist.append(person)
            pos = len(book.waitlist)
            print(
                f"Waitlisted #{pos}: "
                f"{person}"
            )
            return False
        book.borrowed_by = person
        book.due_date = (
            date.today()
            + timedelta(
                days=self.LOAN_DAYS
            )
        )
        print(
            f"{person} borrowed "
            f'"{book.title}" '
            f"due {book.due_date}"
        )
        return True

    def return_book(self, isbn):
        book = self.books.get(isbn)
        if not book:
            return
        days_late = (
            date.today() - book.due_date
        ).days
        fee = 0
        if days_late > 0:
            fee = (
                days_late * self.LATE_FEE
            )
            print(
                f"Late fee: ${fee:.2f} "
                f"({days_late} days)"
            )
        person = book.borrowed_by
        book.borrowed_by = ""
        book.due_date = None
        print(
            f"{person} returned "
            f'"{book.title}"'
        )
        # Auto-lend to waitlist
        if book.waitlist:
            nxt = book.waitlist.pop(0)
            self.borrow(isbn, nxt)


# Demo
lib = Library("City Library")
lib.add_book(
    Book("Python 101", "Author", "001")
)
lib.borrow("001", "Alice")
lib.borrow("001", "Bob")  # waitlisted
lib.return_book("001")    # auto to Bob
