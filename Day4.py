class BankAccount:
    def __init__(self, acc_no, name, balance, acc_type, pin):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance
        self.acc_type = acc_type
        self.pin = pin

    def deposit(self, amount):
        self.balance += amount
        print("Updated balance: ", self.balance)

    def withdraw(self, amount):
        if (amount > self.balance):
            print("Insufficient balance")
            return
        self.balance -= amount
        print("Remaining balance: ", self.balance)

    def check_balance(self):
        print("Current balance: ", self.balance)

    def view_details(self):
        print("Name: ", self.name)
        print("Account number: ", self.acc_no)
        print("Account type: ", self.acc_type)
        print("Balance: ", self.balance)

    def change_pin(self):
        old = int(input("Enter old pin: "))
        if (old == self.pin):
            new = int(input("Enter new pin: "))
            self.pin = new
        else:
            print("Incorrect pin")
            return
        print("Pin changed successfully")

    def apply_interest(self, interest):
        interest_amount = self.balance * interest / 100
        self.balance += interest_amount
        print(self.balance)

ba1 = BankAccount(1100450, "Pavan Kumar", 50000, "Savings", 5858)
ba1.view_details()
ba1.deposit(2550)
ba1.withdraw(5000)
ba1.change_pin()
print("New pin: ", ba1.pin)
ba1.apply_interest(5)