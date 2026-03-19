# Exercise 3 Solution: Fixture Practice
# Run with: pytest ex3_fixtures.py

import pytest


@pytest.fixture
def book_catalog():
    return [
        {
            "title": "Python Crash Course",
            "author": "Eric Matthes",
            "year": 2023,
        },
        {
            "title": "Fluent Python",
            "author": "Luciano Ramalho",
            "year": 2022,
        },
        {
            "title": "Clean Code",
            "author": "Robert Martin",
            "year": 2008,
        },
        {
            "title": "The Pragmatic Prog",
            "author": "Hunt and Thomas",
            "year": 2019,
        },
        {
            "title": "Automate Boring",
            "author": "Al Sweigart",
            "year": 2020,
        },
    ]


def find_book(catalog, title):
    for book in catalog:
        if book["title"] == title:
            return book
    return None


def books_in_range(catalog, start, end):
    return [
        b for b in catalog
        if start <= b["year"] <= end
    ]


def test_catalog_count(book_catalog):
    assert len(book_catalog) == 5


def test_find_by_title(book_catalog):
    book = find_book(
        book_catalog, "Fluent Python"
    )
    assert book is not None
    assert book["author"] == "Luciano Ramalho"


def test_find_missing_title(book_catalog):
    book = find_book(
        book_catalog, "Nonexistent"
    )
    assert book is None


def test_filter_by_year(book_catalog):
    recent = books_in_range(
        book_catalog, 2020, 2025
    )
    assert len(recent) == 3
    titles = [b["title"] for b in recent]
    assert "Python Crash Course" in titles
    assert "Fluent Python" in titles
    assert "Automate Boring" in titles
