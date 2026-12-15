# John Kervin M. Ganzon

expenses = []
subtotal = 0

def print_banner():
    print("=" * 40)
    print("\t\tEXPENSE TRACKER")
    print("\tKnow where your money goes.")
    print("=" * 40)
    print("\nWelcome! This is your personal expense tracker.\n")

def print_menu():
    print("MAIN MENU")
    print("\t[1] Add an expense")
    print("\t[2] View all expenses\t\t(coming soon)")
    print("\t[3] Show total spent")
    print("\t[4] Exit")

def add_expense(expenses, subtotal):
    amount = float(input("Amount? "))

    size_message(amount)

    expenses.append(amount)
    subtotal += amount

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
    print("\tComing Soon: the tracker can't remember each item yet.\n")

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
    print(f"Subtotal:\t\t${subtotal}")
    print(f"Tax ({tax_percent}%):\t\t${tax}")
    print(f"Grand total:\t\t${total}")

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
    print("Made by: John Kervin M. Ganzon | Installment 6")

def main():
    global subtotal

    print_banner()
    name = input("\nWhat's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))
    print(f"Welcome, {name}!")

    while True:
        print_menu()

        choice = int(input("Choose 1-4: "))

        if choice == 1:
            subtotal = add_expense(expenses, subtotal)
        elif choice == 2:
            show_expense(expenses)
        elif choice == 3:
            show_total(expenses, subtotal, tax_percent, budget)
        elif choice == 4:
            print_footer(name)
            break
        else:
            print("\tPlease choose 1, 2, 3, or 4")

if __name__ == "__main__":
    main()