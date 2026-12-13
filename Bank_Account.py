account_no = [1001, 1002, 1003, 1004, 1005]

names = ["Rahul Sharma", "Ananya Das", "Arjun Kumar",
         "Priya Roy", "Amit Singh"]

types = ["Savings", "Current", "Savings", "Savings", "Current"]

balances = [10000, 15000, 8000, 20000, 12000]

bank_info = ("SR Bank", "Hanumakonda")

account_types = {"Savings", "Current"}

customer = {
    1001: "Rahul Sharma",
    1002: "Ananya Das",
    1003: "Arjun Kumar",
    1004: "Priya Roy",
    1005: "Amit Singh"
}


def display_accounts():
    for i in range(len(account_no)):
        print(account_no[i], names[i], types[i], balances[i])


def search_account():
    acc = int(input("Enter account number: "))

    if acc in account_no:
        i = account_no.index(acc)
        print("Account Number:", account_no[i])
        print("Customer Name:", names[i])
        print("Account Type:", types[i])
        print("Balance:", balances[i])
    else:
        print("Account Not Found")


def deposit_money():
    acc = int(input("Enter account number: "))

    if acc in account_no:
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            i = account_no.index(acc)
            balances[i] = balances[i] + amount
            print("Deposit Successful")
            print("New Balance:", balances[i])
        else:
            print("Invalid deposit amount")
    else:
        print("Account Not Found")


def withdraw_money():
    acc = int(input("Enter account number: "))

    if acc in account_no:
        amount = float(input("Enter withdrawal amount: "))

        i = account_no.index(acc)

        if amount <= 0:
            print("Invalid withdrawal amount")
        elif amount > balances[i]:
            print("Insufficient Balance")
        else:
            balances[i] = balances[i] - amount
            print("Withdrawal Successful")
            print("Remaining Balance:", balances[i])
    else:
        print("Account Not Found")


def check_balance():
    acc = int(input("Enter account number: "))

    if acc in account_no:
        i = account_no.index(acc)
        print("Current Balance:", balances[i])
    else:
        print("Account Not Found")


def bank_report():
    total = 0
    savings = 0
    current = 0

    for i in range(len(balances)):
        total = total + balances[i]

        if types[i] == "Savings":
            savings = savings + 1
        else:
            current = current + 1

    highest = max(balances)
    i = balances.index(highest)

    print("Total Accounts:", len(account_no))
    print("Total Bank Balance:", total)
    print("Highest Balance:", names[i], highest)
    print("Savings Accounts:", savings)
    print("Current Accounts:", current)


while True:
    print("\n===== BANK ACCOUNT MANAGEMENT =====")
    print("1. Display All Accounts")
    print("2. Search Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Balance")
    print("6. Bank Report")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_accounts()

    elif choice == "2":
        search_account()

    elif choice == "3":
        deposit_money()

    elif choice == "4":
        withdraw_money()

    elif choice == "5":
        check_balance()

    elif choice == "6":
        bank_report()

    elif choice == "7":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")