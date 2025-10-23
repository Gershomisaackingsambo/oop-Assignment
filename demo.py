# demo.py
from operations import *

print("=== ADD BOOKS ===")
print(add_book("B001", "Python Basics", "John Doe", "Non-Fiction", 3))
print(add_book("B002", "Space Journey", "Jane Smith", "Sci-Fi", 2))

print("\n=== ADD MEMBERS ===")
print(add_member(1, "Alice", "alice@example.com"))
print(add_member(2, "Bob", "bob@example.com"))

print("\n=== SEARCH BOOKS ===")
print(search_books("Python"))

print("\n=== BORROW BOOK ===")
print(borrow_book(1, "B001"))
print(borrow_book(1, "B001"))  # Borrow again

print("\n=== RETURN BOOK ===")
print(return_book(1, "B001"))

print("\n=== DELETE BOOK ===")
print(delete_book("B002"))

print("\n=== FINAL BOOK RECORDS ===")
print(books)
print("\n=== FINAL MEMBER RECORDS ===")
print(members)