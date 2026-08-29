#encapsulation is nothing but hide the value
import re
class BankAccount:
    def __init__(self, name, acc_no, phone, email, balance=1000):
        self.__balance= balance
        self.name= name
        self.acc_no= acc_no
        self.phone= phone
        self.email= email
        
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
            print(f"YOUR CURRENT BALANCE:- {self.__balance}")
        else:
            print("Invalid deposit amount!")
            
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdraw: {amount}")
            print(f"YOUR CURRENT BALANCE:- {self.__balance}")
        else:
            print("Invalid withdraw amount!")
            
    def get_balance(self):
        return self.__balance
    
    def display_info(self):
        print("\n Account Details ")
        print(f"Name: {self.name}")
        print(f"Account Number: {self.acc_no}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")
        print(f"Balance: {self.__balance}")
        
    def update_info(self):
        print("\n ----Editing options---- ")
        print(" *For Edit your name Enter 1\n *For Edit your phone number Enter 2\n *For Edit your Email id Enter 3")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            print(f"OLD NAME:{self.name}")
            name1 = input("Enter new name: ")
            if self.name==name1:
                print("NO UPDATION,It's same!,try again")
            else:
                self.name = name1
                print("New Name updated successfully!")
        elif choice == 2:
            print(f"OLD PHONE NUMBER:{self.phone}")
            phone1 = input("Enter new phone number: ")
            if self.phone==phone1:
                print("NO UPDATION,It's same!,try again")
            else:
                self.phone = phone1
                print("New Phone number updated successfully!")
        elif choice == 3:
            print(f"OLD EMAIL ID:{self.email}")
            email1 = input("Enter new email: ")
            if self.email==email1:
                print("NO UPDATION,It's same!,try again")
            else:
                self.email = email1
                print("New Email updated successfully!")
        else:
            print("Invalid choice!")

#--usage--
name = input("Customer name: ")

try:
    acc_no = int(input("Account number: "))
except ValueError:
    print("Enter correct account number...")
    acc_no = int(input("Account number: "))
    
phone = input("Phone number: ")
if (len(phone)<10):
    print("Check your phone number, It's Invalid.Try again!")
    phone = input("Phone number: ")
    
email = input("Email: ")
if re.findall("@gmail.com",email):
    print("ok,Thank you for your details!!")
else:
    print("your Email id is Invalid!,Try again!")
    email = input("Email: ")
    
acc = BankAccount(name, acc_no, phone, email)
while True:
    print("\n ----Bank Menu----")
    print(" *For DEPOSIT Enter 1\n *For WITHDRAW Enter 2\n *For CHECK BALANCE Enter 3\n *For EDIT your account Enter 4\n *For view YOUR ACCOUNT Enter 5\n *For EXIT Enter 6")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        deposit = int(input("Enter deposit amount: "))
        acc.deposit(deposit)
    elif choice == 2:
        withdraw = int(input("Enter withdraw amount: "))
        acc.withdraw(withdraw)
    elif choice == 3:
        print(f"Current Balance = {acc.get_balance()}")
    elif choice == 4:
        acc.update_info()
    elif choice == 5:
        acc.display_info()
    elif choice == 6:
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice! Please enter 1–6.")

#Trying to access private variable directly (not allowed)
    #print(acc.__balance)  #This will raise an AttributeError'''



