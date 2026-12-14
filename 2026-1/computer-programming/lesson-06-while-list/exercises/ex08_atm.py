# Page 3
# Exercise 08 — ATM
# Simulate the operation of a simplified ATM. The program must start with a
# balance of R$ 1,000.00 and show the user a menu of options in a loop. The
# menu must offer the following operations:
#   1 — Check balance
#   2 — Withdraw
#   3 — Deposit
#   0 — End session
#
# System rules:
#   - On a withdrawal, the requested amount cannot be greater than the
#     available balance and cannot be less than or equal to zero.
#   - On a deposit, the amount must be greater than zero.
#   - Any option other than 0, 1, 2 or 3 must show an invalid option message.
#   - When ending, show the session's final balance.

MENU = """
1 - Check balance
2 - Withdraw
3 - Deposit
0 - End session"""

balance = 1000.00

option = None
while option != 0:
    print(MENU)
    option = int(input("Choose an option: "))

    match option:
        case 1:
            print(f"Current balance: R$ {balance:.2f}")
        case 2:
            amount = float(input("Withdrawal amount: R$ "))
            if amount <= 0:
                print("Invalid amount: the withdrawal must be greater than zero.")
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print(f"Withdrawal completed. Current balance: R$ {balance:.2f}")
        case 3:
            amount = float(input("Deposit amount: R$ "))
            if amount <= 0:
                print("Invalid amount: the deposit must be greater than zero.")
            else:
                balance += amount
                print(f"Deposit completed. Current balance: R$ {balance:.2f}")
        case 0:
            print(f"Session ended. Final balance: R$ {balance:.2f}")
        case _:
            print("Invalid option!")
