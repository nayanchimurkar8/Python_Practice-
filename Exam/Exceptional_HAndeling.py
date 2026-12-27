# Create a Python program for ATM withdrawal. If the withdrawal amount is greater than the balance, display an insufficient balance message. Handle invalid input and negative amounts.

try:
    balance = 10000
    amount = int(input("Enter withdrawal amount: "))
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if amount > balance:
        raise Exception("Insufficient balance")
    balance = balance - amount
    print("Withdrawal successful")
    print("Remaining balance:", balance)
except ValueError as e:
    print("Invalid amount:", e)
except Exception as e:
    print("Error:", e)
finally:
    print("Thank you for using ATM")
