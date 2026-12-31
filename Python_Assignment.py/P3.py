# Q3. Online Shopping Order Management System (Difficult – 8 Marks)
# Create a Python program for an online shopping order system.
# 1.Create a class named Order with:
# oOrder ID
# oProduct Name
# oQuantity
# oAvailable Stock
# 2.Create the following methods:
# oplace_order()
# oupdate_stock()
# odisplay_order()
# 3.Handle the following exceptions:
# oInvalid Order ID
# oQuantity less than or equal to zero
# oOrdered quantity greater than available stock
# 4.Create two threads:
# oOrder Processing Thread
# oStock Update Thread
# 5.Display the updated stock after order processing.

import threading

class Order:
    def __init__(self, oid, product, quantity, stock):
        self.oid = oid
        self.product = product
        self.quantity = quantity
        self.stock = stock

    def place_order(self):
        print("\nOrder Processing")
        print("Order ID:", self.oid)
        print("Product Name:", self.product)
        print("Quantity:", self.quantity)
        print("Order placed successfully")

    def update_stock(self):
        self.stock = self.stock - self.quantity
        print("Stock updated successfully")

    def display_order(self):
        print("\nUpdated Order Details")
        print("Order ID:", self.oid)
        print("Product:", self.product)
        print("Remaining Stock:", self.stock)


try:
    oid = input("Enter Order ID: ")

    if not oid.isdigit():
        raise ValueError("Invalid Order ID")

    product = input("Enter Product Name: ")

    quantity = int(input("Enter Quantity: "))
    stock = int(input("Enter Available Stock: "))

    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")

    if quantity > stock:
        raise ValueError("Ordered quantity is greater than available stock")

    order = Order(oid, product, quantity, stock)

    # First Thread: Order Processing
    t1 = threading.Thread(target=order.place_order)

    # Second Thread: Stock Update
    t2 = threading.Thread(target=order.update_stock)

    t1.start()
    t1.join()

    t2.start()
    t2.join()

    order.display_order()

except ValueError as e:
    print("Error:", e)
