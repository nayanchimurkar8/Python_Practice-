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

#Q2. Hospital Patient Management System (Moderate – 7 Marks)
# Create a Python program to manage patient registration and consultation using
# multithreading.
# 1. Create a class named Patient with:
# o Patient ID
# o Patient Name
# o Disease Name
# 2. Create two threads:
# o Registration Thread
# o Consultation Thread
# 3. The Registration Thread should display patient details.
# 4. The Consultation Thread should display consultation status.
# 5. Handle the following exceptions:
# o Patient ID should be numeric.
# o Patient Name should not be empty.
# o Disease Name should not be empty.

import threading

class Patient:
    def __init__(self, pid, name, disease):
        self.pid = pid
        self.name = name
        self.disease = disease

    def registration(self):
        print("\n Patient Registration ")
        print("Patient ID:", self.pid)
        print("Patient Name:", self.name)
        print("Disease Name:", self.disease)

    def consultation(self):
        print("\n Consultation ")
        print("Patient", self.name, "is under consultation.")
        print("Consultation completed.")

try:
    pid = input("Enter Patient ID: ")
    if not pid.isdigit():
        raise ValueError("Patient ID must be numeric")
    name = input("Enter Patient Name: ")
    if name == "":
        raise ValueError("Patient Name cannot be empty")
    disease = input("Enter Disease Name: ")
    if disease == "":
        raise ValueError("Disease Name cannot be empty")
    p = Patient(pid, name, disease)
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)
    t1.start()
    t2.start()
    t1.join()
    t2.join()
except ValueError as e:
    print("Error:", e)
