# Simple Personal Financial Tracker

A small command-line application written in Python for recording income, expenses, and investments during a program session. It groups income and expenses by category and investments by product, then displays totals and net income.

## Features

- Add income under a category.
- Add expenses under a category.
- Add investments under a product name.
- View totals for income, expenses, and investments, along with net income.
- Reject an investment amount that is greater than the current net income and display a warning.

Net income is calculated as:

```text
net income = total income - total expenses
```

## Requirements

- Python 3
- No third-party packages are required.

## Run the program

Open a terminal in the project directory and run:

```bash
python financialTracker.py
```

Depending on your system, you may need to use `python3` instead of `python`.

## How to use

Choose an option from the menu:

| Option | Action |
| --- | --- |
| `1` | Add income and enter its category |
| `2` | Add an expense and enter its category |
| `3` | Add an investment and enter its product name |
| `4` | Display the financial summary |
| `q` | Quit the program |

Enter amounts as numbers, for example `250` or `125.50`. The program currently displays currency amounts with a dollar sign.

## Data storage

Transactions are kept in memory while the program is running. They are cleared when the program exits; this version does not save data to a file or database.

## Inspiration

This project was inspired by Tutorialspoint's [Personal Budget Tracker in Python](https://www.tutorialspoint.com/python/personal_budget_tracker_in_python.htm). This repository is a separate, simple implementation with income, expenses, and investment tracking.
