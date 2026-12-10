expenses = []

def add_expense():
    print("Give the description of this expense")
    description = input()
    amount = float(input("Enter the amount"))
    category = input("Enter the category")

    expense = {
        "description":description,
        "amount":amount,
        "category":category
    }

    expenses.append(expense)

    print("Details added successfully")

def view_all_expenses():
    print("=================================================")
    print("All Expenses")
    print("=================================================")
    #i = 0
    #for expense in expenses:
        #i += 1
        #print(i,".", expense["description"])
        #print("Amount:", expense["amount"])
        #print("Category:", expense["category"])
    #better approach is to use enumerate()
    for i, expense in enumerate(expenses, start=1):
        print(i, ".", expense["description"])
        print("Amount:", expense["amount"])
        print("Category:", expense["category"])

def view_total_spending():
    total_spending = 0
    for i in expenses:
        total_spending += i["amount"] #expenses[i]["amount"] i already contains the dictionaries so we can access its elements directly
    print("Total spending:", total_spending)
    if not expenses:
        print("No expenses found!")
        return

while(True):
    print("=================================================")
    print("Personal Expense Tracker")
    print("=================================================")

    print("1) Add expense")
    print("2) View all expenses")
    print("3) View total spending")
    print("4) Filter by category")
    print("5) Delete expense")
    print("6) Exit")

    print("Choose an option:")
    option = int(input()) #data type mismatch error here input() always returns a string while i was comparing int in if statements so first we have to convert it to the right type.

    if option == 1:
        print("Add expense selected")
        add_expense()
    elif option == 2:
        print("View all expenses selected")
        view_all_expenses()
    elif option == 3:
        print("View total spending selected")
        view_total_spending()
    elif option == 4:
        print("Filter by category selected")
    elif option == 5:
        print("Delete expense selected")
    elif option == 6:
        print("Exiting the menu")
        break
    else:
        print("Invalid choice")