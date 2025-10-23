# Mini Library Management System

## Overview
A simple Python-based Library Management System that uses dictionaries, lists, and tuples to manage books and members.  
It allows adding, updating, deleting, searching, borrowing, and returning books.

## Files
- operations.py — all system functions
- demo.py — demonstration of system features
- tests.py — simple unit tests
- UML.png — hand-drawn UML diagram
- DesignRationale.pdf — explanation of design choices

## How to Run

### Run the Demo
```bash
python demo.py

### Run Tests
```bash
python tests.py

## Example Output
=== ADD BOOKS ===
Book added successfully.
Book added successfully.
=== ADD MEMBERS ===
Member added successfully.
Member added successfully.
=== SEARCH BOOKS ===
[{'B001': {'title': 'Python Basics, 'author':
'John Doe, 'genre': 'Non-Fiction',
'total_copies': 3, 'available_copies': 3}}]
=== BORROW BOOK ===
Book borrowed successfully.
Book borrowed successfully.
=== RETURN BOOK ===
Book returned successfully.
All tests passed successfully!
