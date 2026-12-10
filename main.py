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
    elif option == 2:
        print("View all expenses selected")
    elif option == 3:
        print("View total spending selected")
    elif option == 4:
        print("Filter by category selected")
    elif option == 5:
        print("Delete expense selected")
    elif option == 6:
        print("Exiting the menu")
        break
    else:
        print("Invalid choice")