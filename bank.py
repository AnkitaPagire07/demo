import pickle
import os
import pathlib

class Account:
    def _init_(self):
        self.accNo = 0
        self.name = ''
        self.deposit = 0
        self.type = ''

    def createAccount(self):
        self.accNo = int(input("Enter the account no: "))
        self.name = input("Enter the account holder name: ")
       
        accounts = loadAccounts()
        if any(account.name == self.name for account in accounts):
            print("An account with this name already exists. Please try again with a different name.")
            return False
        self.type = input("Enter the type of account [C/S]: ").upper()
        while True:
            self.deposit = int(input("Enter the initial amount (>=500 for Saving, >=1000 for Current): "))
            if (self.type == 'S' and self.deposit >= 500) or (self.type == 'C' and self.deposit >= 1000):
                break
            else:
                print("Invalid amount. Please try again.")
        print("\nAccount Created\n")
        return True

    def showAccount(self):
        print(f"Account Number: {self.accNo}")
        print(f"Account Holder Name: {self.name}")
        print(f"Type of Account: {self.type}")
        print(f"Balance: {self.deposit}")

    def modifyAccount(self):
        self.name = input("Modify Account Holder Name: ")
        self.type = input("Modify type of Account: ").upper()
        while True:
            self.deposit = int(input("Modify Balance: "))
            if (self.type == 'S' and self.deposit >= 500) or (self.type == 'C' and self.deposit >= 1000):
                break
            else:
                print("Invalid amount. Please try again.")

    def depositAmount(self, amount):
        self.deposit += amount

    def withdrawAmount(self, amount):
        if amount <= self.deposit:
            self.deposit -= amount
        else:
            print("Insufficient balance!")

    def report(self):
        print(f"{self.accNo} {self.name} {self.type} {self.deposit}")


# Function to load accounts from file
def loadAccounts():
    file = pathlib.Path("accounts.data")
    if file.exists():
        with open('accounts.data', 'rb') as infile:
            return pickle.load(infile)
    else:
        return []

# Function to save accounts to file
def saveAccounts(accounts):
    with open('accounts.data', 'wb') as outfile:
        pickle.dump(accounts, outfile)


def intro():
    print("\t\t\t\t***********************")
    print("\t\t\t\tBANK MANAGEMENT SYSTEM")
    print("\t\t\t\t************************")
    input("Press Enter to Continue: ")


def writeAccount():
    account = Account()
    if account.createAccount():
        accounts = loadAccounts()
        accounts.append(account)
        saveAccounts(accounts)


def displayAll():
    accounts = loadAccounts()
    if accounts:
        for account in accounts:
            account.showAccount()
    else:
        print("No records to display")


def displaySp(num):
    accounts = loadAccounts()
    found = False
    for account in accounts:
        if account.accNo == num:
            account.showAccount()
            found = True
    if not found:
        print("No existing record with this number")


def depositAndWithdraw(num1, num2):
    accounts = loadAccounts()
    for account in accounts:
        if account.accNo == num1:
            if num2 == 1:
                amount = int(input("Enter the amount to deposit: "))
                account.depositAmount(amount)
                print("Your account is updated")
            elif num2 == 2:
                amount = int(input("Enter the amount to withdraw: "))
                account.withdrawAmount(amount)
            saveAccounts(accounts)
            return
    print("Account not found")


def deleteAccount(num):
    accounts = loadAccounts()
    accounts = [account for account in accounts if account.accNo != num]
    saveAccounts(accounts)


def modifyAccount(num):
    accounts = loadAccounts()
    for account in accounts:
        if account.accNo == num:
            account.modifyAccount()
            saveAccounts(accounts)
            return
    print("Account not found")


intro()

while True:
    print("\tMAIN MENU")
    print("\t1. NEW ACCOUNT")
    print("\t2. DEPOSIT AMOUNT")
    print("\t3. WITHDRAW AMOUNT")
    print("\t4. BALANCE ENQUIRY")
    print("\t5. ALL ACCOUNT HOLDER LIST")
    print("\t6. CLOSE AN ACCOUNT")
    print("\t7. MODIFY AN ACCOUNT")
    print("\t8. EXIT")
    choice = input("Select Your Option (1-8): ")

    if choice == '1':
        writeAccount()
    elif choice == '2':
        num = int(input("\tEnter The account No. : "))
        depositAndWithdraw(num, 1)
    elif choice == '3':
        num = int(input("\tEnter The account No. : "))
        depositAndWithdraw(num, 2)
    elif choice == '4':
        num = int(input("\tEnter The account No. : "))
        displaySp(num)
    elif choice == '5':
        displayAll()
    elif choice == '6':
        num = int(input("\tEnter The account No. : "))
        deleteAccount(num)
    elif choice == '7':
        num = int(input("\tEnter The account No. : "))
        modifyAccount(num)
    elif choice == '8':
        print("\tThanks for using the bank management system")
        break
    else:
        print("Invalid choice")
