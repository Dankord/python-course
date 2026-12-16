# John Kervin M. Ganzon
# Installment 7

expenses = []

def print_banner():
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print("\nWelcome! This is your personal expense tracker.\n")

def print_menu():
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses")
    print("\t[3] Show total spent")
    print("\t[4] Exit")

def load_expenses():
    expenses = []

    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                line = line.strip()

                if not line:
                    continue

                try:
                    item, amount, category = line.split(",", 2)
                    item = item.strip()
                    amount = float(amount.strip())
                    category = item.strip()

                    expenses.append((item, amount, category))

                except ValueError:
                    continue

    except FileNotFoundError:
        pass

    return expenses

def save_expenses(expenses):
    with open("expenses.csv", "w") as file:
        for item, amount, category in expenses:
            file.write(f"{item}, {amount}, {category}\n")

def ask_number(prompt):
    while True:
        try:
            number = float(input(prompt).strip().replace(",", ""))
            return number
        except ValueError:
            print("\tPlease enter a valid number. e.g. 4.50")

def add_expense(expenses, subtotal):
    item = input("Item? ").strip().title().replace(",", "")
    amount = ask_number("Amount? $")
    category = input("Category? ").strip().lower().replace(",", "")

    size_message(amount)

    expenses.append((item, amount, category))
    subtotal += amount

    save_expenses(expenses)

    return subtotal

def size_message(amount):
    if amount > 200:
        print("\tHuge Expense - are you sure?")
    elif amount > 100:
        print("\tBig Expense.")
    elif amount > 50:
        print("\tModerate Expense.")
    else:
        print("\tSmall expense.")

def show_expense(expenses):
    if not expenses:
        print("\tNo expenses recorded yet.")
    else:
        for i, (item, amount, category) in enumerate(expenses, start=1):
            print(f"\t{i}. {item} ({category}):\t ${amount:.2f}")

def calculate_tax(subtotal, tax_percent):
    return subtotal * (tax_percent / 100)

def show_total(expenses,subtotal, tax_percent, budget):
    tax = calculate_tax(subtotal, tax_percent)

    total = subtotal + tax
    over_budget = total - budget
    left = budget - total

    print("-" * 40)
    print("SUMMARY")
    print(f"Expenses:\t\t{len(expenses)}")
    print(f"Subtotal:\t\t${subtotal:.2f}")
    print(f"Tax ({tax_percent}%):\t\t${tax:.2f}")
    print(f"Grand total:\t\t${total:.2f}")

        # Installment 4
    if total > budget:
        print(f"Over budget by ${over_budget}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left} left.")
    else:
        print(f"Within budget: ${left} left.")

def print_footer(name):
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: John Kervin M. Ganzon | Installment 7")

def main():
    expenses = load_expenses()
    subtotal = sum(amount for item, amount, category in expenses)

    print_banner()
    name = input("\nWhat's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? $")
    print(f"Welcome, {name}!")

    while True:
        print_menu()

        choice = input("Choose 1-4: ").strip()

        if choice == "1":
            subtotal = add_expense(expenses, subtotal)
        elif choice == "2":
            show_expense(expenses)
        elif choice == "3":
            show_total(expenses, subtotal, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
            break
        else:
            print("\tPlease choose 1, 2, 3, or 4")

if __name__ == "__main__":
    main()