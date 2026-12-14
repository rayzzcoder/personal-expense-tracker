import json

expenses = []
categories = ("food","fuel","travel","shopping","rent","entertainment")

def add_expense():

    while True: 
        print("Give the description of this expense:")
        description = input()
        description = description.strip()
        if description == "":
            print("Description cannot be empty")
            continue
        description = description.title()
        break

    while True:
        try:
            amount = float(input("Enter the amount:"))
            if amount > 0:
                break
            else:
                print("Amount must be greater than zero.")
        except ValueError:
            print("Try entering a valid number.")

    while True:
        view_categories()
        category_selected = input("Enter the category:")
        category_selected = category_selected.strip()

        valid_category = False
        matching_category = None

        for category in categories:
            if category_selected.lower() == category.lower():
                valid_category = True
                matching_category = category
                break
            
        if valid_category:
            print("Valid category selected.")
            break
        else:
            print("Invalid category selected. Try again.")

    expense = {
        "description":description,
        "amount":amount,
        "category":matching_category
    }

    expenses.append(expense)

    print("Details added successfully")

def view_all_expenses():
    print("=================================================")
    print("All Expenses")
    print("=================================================")
    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. {expense['description']}")
        print(f"Amount: {expense['amount']:.2f}")
        print(f"Category: {expense['category']}")

def view_expenses_by_category():
    if not expenses:
        print("No expenses found!")
        return
    my_dict = {}
    for expense in expenses:
        category = expense["category"]
        if category not in my_dict:
            my_dict[category] = []
        my_dict[category].append(expense)   
    for category,category_expenses in my_dict.items():
        print(category)
        for i,category_expense in enumerate(category_expenses,start=1):
            print(f"{i}. {category_expense['description']} - {category_expense['amount']:.2f}")

def view_total_spending():
    if not expenses:
        print("No expenses found!")
        return
    total_spending = 0
    for i in expenses:
        total_spending += i["amount"]
    print(f"Total spending: {total_spending:.2f}")

def view_categories():
    print("All available categories")
    for i, category in enumerate(categories,start=1):
        print(i,".",category)
    
def filter_by_category():
    category = input("Enter the category:")
    category = category.strip().lower()
    found = False
    for i, expense in enumerate(expenses, start=1):
        if expense["category"].lower() == category:
            print("Expenses in", category, ":")
            print(f"{i}. {expense['description']} - {expense['amount']:.2f}")
            found = True
    if not found:
        print("No matching category")

def save_expenses():
    with open("expenses.json","w") as file:
        json.dump(expenses,file,indent=4)

def load_expenses():
    global expenses
    try:    
        with open("expenses.json","r") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        print("File does not exists yet")
        save_expenses()
    except json.JSONDecodeError:
        print("JSON file is corrupted or broken.")
        expenses = []
        print("File is now empty. You can add the expenses again to create a new file.")

def delete_expense():
    view_all_expenses()
    if not expenses:
        return
    while True:
        try:    
            delete_num = int(input("Select which to delete (press 0 to exit without deleting):"))
            if delete_num == 0:
                print("Deletion cancelled!")
                return
            if delete_num > 0 and delete_num <= len(expenses):
                break
            else:
                print("Invalid selection. Choose an existing expense number.")
        except ValueError:
            print("Try entering a number")
    expenses.pop(delete_num-1)

def expense_comparison(expenses_month_1, expenses_month_2):
    months_union = expenses_month_1 | expenses_month_2
    months_intersection = expenses_month_1 & expenses_month_2
    months_difference = expenses_month_1 - expenses_month_2
    months_symmetric_difference = expenses_month_1 ^ expenses_month_2
    return months_union, months_intersection, months_difference, months_symmetric_difference

def get_descriptions():
    if not expenses:
        return
    descriptions = [expense["description"] for expense in expenses]
    return descriptions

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
    print("7) View available Categories")
    print("8) Expense comparison of 2 months")
    print("9) View expenses by category")
    print("10) Get all descriptions")

    print("Choose an option:")
    try:
        option = int(input())
    except ValueError:
        print("Try entering a number")
        continue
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
    elif option == 7:
        print("View available categories")
        view_categories()

    elif option == 8:
        print("Expense comparison of month_1 and month_2")
        expenses_month_1 = set()
        expenses_month_2 = set()
        while True:
            category = input("Enter a month 1 category (or type done): ")
            category = category.strip().lower()
            if category == "done":
                break
            if category not in categories:
                print("Invalid category. Try again.")
                continue
            expenses_month_1.add(category)
        while True:
            category = input("Enter a month 2 category (or type done): ")
            category = category.strip().lower()
            if category == "done":
                break
            if category not in categories:
                print("Invalid category. Try again.")
                continue
            expenses_month_2.add(category)

        result_expenses_union, result_expenses_intersection, result_expenses_difference, result_expenses_symmetric_difference = expense_comparison(expenses_month_1,expenses_month_2)

        print("Union",result_expenses_union)
        print("Intersection",result_expenses_intersection)
        print("Difference",result_expenses_difference)
        print("Symmetric Difference",result_expenses_symmetric_difference)

    elif option == 9:
        print("View expenses by category selected")
        view_expenses_by_category()
    elif option == 10:
        print("Get all descriptions selected")
        descriptions = get_descriptions()
        print(descriptions)
    else:
        print("Invalid choice")