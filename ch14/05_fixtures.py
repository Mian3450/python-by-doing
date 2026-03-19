# 05_fixtures.py
# Fixture examples
# Run with: pytest 05_fixtures.py

import pytest
from pathlib import Path


@pytest.fixture
def contacts():
    return [
        {
            "name": "Alice",
            "email": "a@test.com",
        },
        {
            "name": "Bob",
            "email": "b@test.com",
        },
        {
            "name": "Carol",
            "email": "c@test.com",
        },
    ]


def test_contact_count(contacts):
    assert len(contacts) == 3


def test_first_contact_name(contacts):
    assert contacts[0]["name"] == "Alice"


def test_all_have_email(contacts):
    for contact in contacts:
        assert "email" in contact


# --- tmp_path fixture examples ---

def save_report(path, lines):
    path.write_text("\n".join(lines))


def load_report(path):
    text = path.read_text()
    return text.strip().split("\n")


def test_save_and_load(tmp_path):
    report = tmp_path / "report.txt"
    lines = ["Line 1", "Line 2", "Line 3"]

    save_report(report, lines)
    loaded = load_report(report)

    assert loaded == lines


def test_empty_report(tmp_path):
    report = tmp_path / "empty.txt"
    save_report(report, [])
    loaded = load_report(report)
    assert loaded == [""]
