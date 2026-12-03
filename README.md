# Expense Tracker - Project 3

A Python console application for managing expenses
using JSON files and a MySQL database.

## Features

- Add expenses.
- Save expenses to JSON, MySQL, or both.
- View expenses from files or database.
- Filter expenses by category and date.
- Calculate total expenses.
- Export expenses to CSV.

## Technologies

- Python
- MySQL
- MAMP
- Pipenv
- PyYAML

## Project Structure

- src/main.py: Starts the application.
- src/cli.py: User interface.
- src/models.py: Expense model.
- src/expense_manager.py: Expense management.
- src/storage.py: JSON and CSV storage.
- src/database.py: MySQL connection and queries.
- config.yaml: Local database configuration.

## How to Run

1. Start MySQL using MAMP.
2. Create the expense_tracker database and tables.
3. Configure the local config.yaml file.
4. Install dependencies:

   python -m pipenv install

5. Run the application:

   python -m pipenv run python -m src.main

## Security

The config.yaml file is excluded from GitHub
using .gitignore to protect database credentials.