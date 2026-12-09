#Q1. Movie Ticket Booking System (Easy – 5 Marks)
# Create a Python program for a movie ticket booking system.
# 1. Accept the following details from the user:
# o Customer Name
# o Number of Tickets
# o Ticket Price
# 2. Calculate and display the total ticket cost.
# 3. Handle the following errors using exception handling:
# o Customer name should not be empty.
# o Number of tickets should be greater than 0.
# o Ticket price should be greater than 0.
# o Invalid input type.
try:
    name = input("Enter customer name: ")
    if name == "":
        print("Name cannot be empty")
    else:
        tickets = int(input("Enter number of tickets: "))
        price = int(input("Enter ticket price: "))
        if tickets <= 0:
            print("Tickets must be greater than 0")
        elif price <= 0:
            print("Price must be greater than 0")
        else:
            total = tickets * price
            print("Customer Name:", name)
            print("Number of Tickets:", tickets)
            print("Ticket Price:", price)
            print("Total Cost:", total)
except ValueError:
    print("Invalid input! Please enter correct values.")