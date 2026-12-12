import threading
class BankAccount:

    def __init__(self, acc_no, holder_name, balance):
        self.acc_no = acc_no
        self.holder_name = holder_name
        self.balance = balance

    def deposit(self, acc, amount):
        try:
            if acc != self.acc_no:
                raise ValueError("Invalid Account Number")
            if amount <= 0:
                raise ValueError("Amount must be greater than zero")
            self.balance = self.balance + amount
            print(amount, "deposited successfully")
        except ValueError as e:
            print("Error:", e)

    def withdraw(self, acc, amount):
        try:
            if acc != self.acc_no:
                raise ValueError("Invalid Account Number")
            if amount <= 0:
                raise ValueError("Amount must be greater than zero")
            if amount > self.balance:
                raise ValueError("Insufficient Balance")
            self.balance = self.balance - amount
            print(amount, "withdrawn successfully")
        except ValueError as e:
            print("Error:", e)

    def display_balance(self):
        print("\n Bank Account Details ")
        print("Account Number:", self.acc_no)
        print("Account Holder:", self.holder_name)
        print("Available Balance:", self.balance)


# Create object
obj = BankAccount(101, "Nayan", 10000)

# Thread functions
def deposit_thread():
    obj.deposit(101, 5000)

def withdraw_thread():
    obj.withdraw(101, 2000)

# Create threads
t1 = threading.Thread(target=deposit_thread)
t2 = threading.Thread(target=withdraw_thread)
# Start threads
t1.start()
t1.join()
t2.start()
t2.join()
# Display updated balance
obj.display_balance()
