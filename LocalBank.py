import datetime
from colorama import Fore, init
import random

init(autoreset=True)

print("Your Local Bank Simulator")

balance = 0
history = []
inventory = []

Menu = """
1. Balance - shows your bank balance
2. Add - add money
3. History - check transactions
5. Shopping - shop items
4. Quit
"""

def Bank():
    global balance

    while True:
        print(Menu)
        user = input("What would you like to do: ")

        match user:

            case '1':
                print(f"Your Balance: ${balance}")

            case '2':
                try:
                    amount = int(input("How much money do you want to add: "))
                    balance += amount
                    history.append(f"Added ${amount} at {datetime.datetime.now()}")
                    print(Fore.GREEN + f"New Balance: ${balance}")
                except ValueError:
                    print("Please enter a valid number.")

            case '3':
                if history:
                    print("\n--- TRANSACTIONS ---")
                    for item in history:
                        print(item)
                else:
                    print("No transaction history.")

            case '4':
                print("Thanks for using your local bank!")
                break

            case '5':
                Store()

            case _:
                print("Invalid option.")


def Store():
    global balance, inventory

    items = {
        "1": ("Apple", random.randint(1, 20)),
        "2": ("Book", random.randint(5, 30)),
        "3": ("Headphones", random.randint(20, 100)),
        "4": ("Back to Bank", 0)
    }

    while True:
        print(f"""
--- SHOP ---
1. Apple - ${items["1"][1]}
2. Book - ${items["2"][1]}
3. Headphones - ${items["3"][1]}
4. Back to Bank
""")

        choice = input("Choose item: ")

        if choice == "4":
            break

        if choice in items:
            name, price = items[choice]

            if balance >= price:
                balance -= price
                inventory.append(name)
                history.append(f"Bought {name} for ${price} at {datetime.datetime.now()}")
                print(f"You bought {name}! New balance: ${balance}")
            else:
                print("Not enough money!")
        else:
            print("Invalid choice.")


Bank()