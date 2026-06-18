# Local Bank Simulator (Python)

A simple console-based banking simulator built in Python.  
This project is designed for learning core programming concepts like functions, loops, error handling, and basic state management.

---

## Features

- Check your balance
- Add money with input validation
- Transaction history with timestamps
- Shop system with random item prices
- Inventory tracking for purchased items
- Menu-driven interface using match-case
- Exit option with clean shutdown

---

## Shop System

The built-in shop allows you to purchase items using your balance:

- Apple (random price)
- Book (random price)
- Headphones (random price)

Each purchase:
- Deducts from your balance
- Gets saved to inventory
- Is logged in transaction history

---

## Requirements

- Python 3.10+ (required for match-case)
- pip installed

Install dependencies:

```bash
pip install colorama
