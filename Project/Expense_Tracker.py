expenses = []  # list of all expenses
print("Welcome to Expense Tracker : Karcha Kam Kiya Karo!")

while True:
    print("\n==== Menu ====")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Karcha")
    print("4. Exit")

    choice = input("Please Enter your Choice: ")

    # Add Expense
    if choice == "1":
        date = input("Kis date par Karcha Kiya: ")
        category = input("Enter the Category (Food, Travel, Dress, Books): ")
        description = input("Aur details dedo: ")
        amount = int(input("Enter the amount: "))

        karcha = {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

        expenses.append(karcha)
        print("\nDone Bro! Expense Added Successfully.")

    # View All Expenses
    elif choice == "2":
        if len(expenses) == 0:
            print("No Expense Added. Jao Pehle Karcha Kro!")
        else:
            print("===== Ye Raha Apka Sara Karcha =====")
            count = 1
            for e in expenses:
                print(f"Karcha {count} -> {e['date']}, {e['category']}, {e['description']}, Rs.{e['amount']}")
                count += 1

    # View Total Spending
    elif choice == "3":
        total = 0
        for e in expenses:
            total += e["amount"]
        print("\nTotal Karcha =", total)

    # Exit
    elif choice == "4":
        print("Thank you for Using My System!")
        break

    else:
        print("Invalid Choice, Try Again!")
