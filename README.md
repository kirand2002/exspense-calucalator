# Python CLI Expense Tracker

A command-line expense management application built using Python, Pydantic, and SQLite. It allows users to manage daily expenses, organize spending by category, and generate monthly expense summaries.

## Features

- **Add Expenses** – Add new expenses with title, amount, category, and date.
- **View Expenses** – Display all recorded expenses.
- **Update Expenses** – Modify existing expense details.
- **Delete Expenses** – Remove expenses using their unique ID.
- **Category Summary** – Calculate total spending for each category.
- **Monthly Summary** – Calculate expenses for a selected month.
- **Data Validation** – Validate expense details using Pydantic.
- **Persistent Storage** – Store expense records in an SQLite database.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pydantic | Data validation |
| SQLite | Database storage |
| SQLite3 | Python database connectivity |
| Type Hints | Static type annotations |
| Git & GitHub | Version control |

## Project Structure

```text
expense_tracker/
│
├── model.py
├── database.py
├── services.py
├── main.py
├── expenses.db
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone <your-github-repository-url>
```

### 2. Navigate to the project directory

```bash
cd expense_tracker
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

Windows:

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Initialize the database

```bash
python database.py
```

### Run the application

```bash
python main.py
```

## Expense Categories

The application supports the following categories:

- Food
- Travel
- Shopping
- Bills

## Example Output

```text
========== ALL EXPENSES ==========

ID: 1
Title: Lunch
Category: Food
Amount: 150.00
Date: 2026-12-11

========== CATEGORY SUMMARY ==========

Food       : ₹350.00
Travel     : ₹150.00
Shopping   : ₹500.00

Total      : ₹1000.00
```

## Learning Objectives

This project focuses on practising:

- Python Object-Oriented Programming (OOP)
- Classes, objects, and instance methods
- Type hints and typed functions
- Pydantic models and field validation
- Lists and dictionaries
- CRUD operations
- SQLite database integration
- SQL queries and parameterized statements
- Exception handling and modular code organization

## Future Improvements

- Implement an interactive CLI using `argparse`.
- Add CSV export functionality.
- Add date-range filtering.
- Implement unit testing using `pytest`.
- Add logging and improved exception handling.

## Author

**Kiran D.**

Python Developer | Backend Development | Learning GenAI

---

*This project is developed as a hands-on Python learning project to strengthen backend development and database fundamentals.*
