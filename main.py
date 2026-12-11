import json

#student = {
#    "name":"Rafay",
#    "age":"23",
#    "skills":["Python","SQL","AI"]
#}

#with open("student.json", "w") as file:
#    json.dump(student,file,indent=4)

#with open("student.json", "r") as file:
#    data = json.load(file)

#print(data)
#print(type(data))
#this was for learning how to read and write in json file.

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
    if not expenses:
        print("No expenses found!")
        return
    total_spending = 0
    for i in expenses:
        total_spending += i["amount"] #expenses[i]["amount"] i already contains the dictionaries so we can access its elements directly
    print("Total spending:", total_spending)
    
def filter_by_category():
    category = input("Enter the category:")
    found = False
    for i, expense in enumerate(expenses, start=1):
        if expense["category"].lower() == category.lower():
            print("Expenses in", category, ":")
            print(i,'.',expense["description"],"-",expense["amount"])
            found = True
    if not found:
        print("No matching category")

def save_expenses():
    with open("expenses.json","w") as file:
        json.dump(expenses,file,indent=4)

def load_expenses():
    global expenses
    with open("expenses.json","r") as file:
        expenses = json.load(file)

def delete_expense():
    view_all_expenses()
    delete_num = int(input("Select which to delete:"))
    expenses.pop(delete_num-1) #-1 because i am using enumerate so my display starts from 1 and lists have indexs from 0.

load_expenses()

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
        save_expenses()
    elif option == 2:
        print("View all expenses selected")
        view_all_expenses()
    elif option == 3:
        print("View total spending selected")
        view_total_spending()
    elif option == 4:
        print("Filter by category selected")
        filter_by_category()
    elif option == 5:
        print("Delete expense selected")
        delete_expense()
        save_expenses()
    elif option == 6:
        print("Exiting the menu")
        break
    else:
        print("Invalid choice")