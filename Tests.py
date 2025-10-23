# tests.py
from operations import *

def test_add_book():
    assert add_book("T001", "Test Book", "Author A", "Fiction", 2) == "Book added successfully."

def test_invalid_genre():
    assert add_book("T002", "Invalid Genre", "Author B", "Adventure", 1) == "Invalid genre."

def test_add_member():
    assert add_member(10, "John", "john@example.com") == "Member added successfully."

def test_borrow_book():
    add_book("T003", "Borrow Test", "Author C", "Fiction", 1)
    add_member(11, "Mary", "mary@example.com")
    assert borrow_book(11, "T003") == "Book borrowed successfully."

def test_borrow_no_copies():
    assert borrow_book(11, "T003") == "No copies available."

test_add_book()
test_invalid_genre()
test_add_member()
test_borrow_book()
test_borrow_no_copies()

print("✅ All tests passed successfully!")