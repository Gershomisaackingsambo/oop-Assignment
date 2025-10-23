# operations.py

# -------- DATA STRUCTURES -------- #

# Tuple of valid genres
GENRES = ("Fiction", "Non-Fiction", "Sci-Fi", "Fantasy", "History", "Biography")

# Dictionary of books (ISBN → details)
books = {}

# List of member dictionaries
members = []


# -------- CORE FUNCTIONS -------- #

def add_book(isbn, title, author, genre, total_copies):
    if isbn in books:
        return "Book already exists."
    if genre not in GENRES:
        return "Invalid genre."
    books[isbn] = {
        "title": title,
        "author": author,
        "genre": genre,
        "total_copies": total_copies,
        "available_copies": total_copies
    }
    return "Book added successfully."


def add_member(member_id, name, email):
    for m in members:
        if m["member_id"] == member_id:
            return "Member already exists."
    members.append({"member_id": member_id, "name": name, "email": email, "borrowed_books": []})
    return "Member added successfully."


def search_books(keyword):
    results = []
    for isbn, book in books.items():
        if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower():
            results.append({isbn: book})
    return results


def update_book(isbn, **kwargs):
    if isbn not in books:
        return "Book not found."
    books[isbn].update(kwargs)
    return "Book updated successfully."


def update_member(member_id, **kwargs):
    for m in members:
        if m["member_id"] == member_id:
            m.update(kwargs)
            return "Member updated successfully."
    return "Member not found."


def delete_book(isbn):
    if isbn not in books:
        return "Book not found."
    for m in members:
        if isbn in m["borrowed_books"]:
            return "Cannot delete: book currently borrowed."
    del books[isbn]
    return "Book deleted successfully."


def delete_member(member_id):
    for m in members:
        if m["member_id"] == member_id:
            if m["borrowed_books"]:
                return "Cannot delete: member still has borrowed books."
            members.remove(m)
            return "Member deleted successfully."
    return "Member not found."


def borrow_book(member_id, isbn):
    if isbn not in books:
        return "Book not found."
    for m in members:
        if m["member_id"] == member_id:
            if len(m["borrowed_books"]) >= 3:
                return "Borrow limit reached."
            if books[isbn]["available_copies"] == 0:
                return "No copies available."
            m["borrowed_books"].append(isbn)
            books[isbn]["available_copies"] -= 1
            return "Book borrowed successfully."
    return "Member not found."


def return_book(member_id, isbn):
    for m in members:
        if m["member_id"] == member_id:
            if isbn in m["borrowed_books"]:
                m["borrowed_books"].remove(isbn)
                books[isbn]["available_copies"] += 1
                return "Book returned successfully."
            return "Book not borrowed by this member."
    return "Member not found."