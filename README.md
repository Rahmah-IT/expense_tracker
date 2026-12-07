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

1. Start MySQL Server.
2. Make sure MySQL and Bash are available.
3. Initialize a new database:

   bash database/initialize_database.sh

4. Copy config_sample.yaml to config.yaml.
5. Configure your database credentials.
6. Install dependencies:

   python -m pipenv install

7. Run the application:

   python -m pipenv run python -m src.main

## Security

- Use a strong database password.
- Replace CHANGE_ME locally before initialization.
- Never commit real database passwords.
- The config.yaml file and database logs are excluded using .gitignore.

## Note

Run the initialization script only once on a new database to avoid duplicate test data.