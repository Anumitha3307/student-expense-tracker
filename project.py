import json

FILE_NAME = "expenses.json"


def main():
    print("Welcome to Student Expense Tracker")
    budget = float(input("Enter your monthly budget: "))

    expenses = load_expenses()

    while True:
        print("\n1. Add expense")
        print("2. Show total expense")
        print("3. Show category summary")
        print("4. Check budget status")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            amount = float(input("Enter amount: "))
            category = input("Enter category: ")
            add_expense(expenses, amount, category)
            save_expenses(expenses)
            print("Expense added successfully")

        elif choice == "2":
            total = calculate_total(expenses)
            print("Total amount spent:", total)

        elif choice == "3":
            summary = category_summary(expenses)
            for category in summary:
                print(category, ":", summary[category])

        elif choice == "4":
            print(check_budget(expenses, budget))

        elif choice == "5":
            print("Exiting program")
            break

        else:
            print("Invalid option, try again")


def add_expense(expenses, amount, category):
    expenses.append({
        "amount": amount,
        "category": category
    })


def calculate_total(expenses):
    total = 0
    for item in expenses:
        total += item["amount"]
    return total


def category_summary(expenses):
    summary = {}
    for item in expenses:
        cat = item["category"]
        if cat in summary:
            summary[cat] += item["amount"]
        else:
            summary[cat] = item["amount"]
    return summary


def check_budget(expenses, budget):
    total = calculate_total(expenses)
    if total > budget:
        return "Warning: You have exceeded your budget"
    else:
        return "You are within your budget"


def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file)


if __name__ == "__main__":
    main()
