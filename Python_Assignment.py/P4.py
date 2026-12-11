# Q4. Library Book Management System (8 Marks)
# Create a Python program for a library book management system.

# 1. Create a class named Library with:
# - Book ID
# - Book Name
# - Number of Books
# - Available Books
# 2. Create the following methods:
# - issue_book()
# - update_books()
# - display_books()
# 3. Handle the following exceptions:
# - Invalid Book ID
# - Number of books less than or equal to zero
# - Requested books greater than available books
# 4. Create two threads:
# - Book Issue Thread
# - Stock Update Thread
# 5. Display the updated available books after issuing.give python code

import threading
class Library:
    def __init__(self, book_id, book_name, total_books, available_books):
        self.book_id = book_id
        self.book_name = book_name
        self.total_books = total_books
        self.available_books = available_books

    def issue_book(self, bid, quantity):
        try:
            if bid != self.book_id:
                raise ValueError("Invalid Book ID")
            if quantity <= 0:
                raise ValueError("Number of books must be greater than zero")
            if quantity > self.available_books:
                raise ValueError("Books are not available")
            self.available_books = self.available_books - quantity
            print(quantity, "books issued successfully")
        except ValueError as e:
            print("Error:", e)

    def update_books(self, quantity):
        self.total_books = self.total_books + quantity
        self.available_books = self.available_books + quantity
        print("Stock updated successfully")

    def display_books(self):
        print("\n Library Details")
        print("Book ID:", self.book_id)
        print("Book Name:", self.book_name)
        print("Total Books:", self.total_books)
        print("Available Books:", self.available_books)

# Create object
obj = Library(101, "Python Programming", 50, 50)

# Thread functions
def book_issue():
    obj.issue_book(101, 5)

def stock_update():
    obj.update_books(10)

# Create threads
t1 = threading.Thread(target=book_issue)
t2 = threading.Thread(target=stock_update)
# Start threads
t1.start()
t1.join()
t2.start()
t2.join()
# Display updated stock
obj.display_books()
