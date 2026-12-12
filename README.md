# Personal Expense Tracker

A simple command-line Personal Expense Tracker built with Python. This project helps users record, manage, and monitor their daily expenses using JSON for persistent data storage.

## Features

- **Add Expenses:** Record an expense with its description, amount, and category.
- **View Expenses:** Display all recorded expenses with their details.
- **Total Spending:** Calculate the total amount spent across all recorded expenses.
- **Filter by Category:** View expenses belonging to a particular category.
- **Delete Expenses:** Remove an expense using its displayed number.
- **Persistent Storage:** Automatically save expenses to a JSON file and load them when the application starts.
- **Input Validation:** Handle invalid numeric inputs and prevent invalid expense amounts or deletion selections.

## Technologies Used

- Python
- JSON
- Python Standard Library

## Project Structure

```text
personal-expense-tracker/
│
├── main.py
├── expenses.json
└── README.md
```

`expenses.json` is generated automatically when the application first runs if it does not already exist.

## Getting Started

### Prerequisites

- Python 3 installed on your system.
- No external Python packages are required.

### Installation

1. Clone the repository:

```bash
git clone https://github.com/rayzzcoder/personal-expense-tracker
```

2. Navigate into the project directory:

```bash
cd personal-expense-tracker
```

3. Run the application:

```bash
python main.py
```

## How to Use

After launching the application, you'll see the following menu:

```text
=================================================
Personal Expense Tracker
=================================================

1) Add expense
2) View all expenses
3) View total spending
4) Filter by category
5) Delete expense
6) Exit
```

Choose an option by entering its corresponding number.

### Example Expense

```json
{
    "description": "Groceries",
    "amount": 1500.0,
    "category": "Food"
}
```

Your expenses are stored locally in `expenses.json`, so they remain available when you restart the application.

## Concepts Practised

This project was developed as a hands-on exercise to practise fundamental Python programming concepts:

- Variables and data types
- Conditional statements
- While and for loops
- Functions
- Lists and dictionaries
- List methods and indexing
- Exception handling (`try/except`)
- File handling (`open`, `read`, and `write`)
- JSON serialization and deserialization (`json.dump()` and `json.load()`)
- Input validation

## Future Improvements

Potential features for future versions:

- Add expense dates.
- Generate monthly spending reports.
- Set monthly budgets.
- Display spending summaries by category.
- Export expense reports to CSV.
- Introduce a graphical user interface.

## Author

Developed as a beginner Python project to strengthen programming fundamentals through practical application.
