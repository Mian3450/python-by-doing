balance = 1000.00

print("=== Bank Account ===")
print(f"Balance: ${balance:,.2f}")
print()
print("1. Check balance")
print("2. Deposit")
print("3. Withdraw")
print("4. Quit")
print()

choice = input("Choose (1-4): ").strip()

match choice:
    case "1":
        print(f"Balance: ${balance:,.2f}")
    case "2":
        amt = input("Deposit amount: $")
        amt = float(amt)
        if amt > 0:
            balance += amt
            msg = f"Deposited ${amt:,.2f}"
            print(msg)
            new = f"New balance: ${balance:,.2f}"
            print(new)
        else:
            print("Amount must be positive.")
    case "3":
        amt = input("Withdraw amount: $")
        amt = float(amt)
        if amt > balance:
            print("Insufficient funds.")
        elif amt <= 0:
            print("Amount must be positive.")
        else:
            balance -= amt
            msg = f"Withdrew ${amt:,.2f}"
            print(msg)
            new = f"Balance: ${balance:,.2f}"
            print(new)
    case "4":
        print("Goodbye!")
    case _:
        print("Invalid choice.")
