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
- config/config.yaml: Local database configuration.
## How to Run

## How to Run

1. Start MySQL Server.
2. Make sure MySQL and Bash are available.
3. Back up existing data before initialization.
4. Initialize the database:

   bash database/initialize_database.sh

5. Enter yes to confirm the database reset.
6. Enter the MySQL root password when requested.
7. Copy config/config_sample.yaml to config/config.yaml.
8. Set the username to expense_tracker_user.
9. Copy the generated password into config/config.yaml using quotes.
10. Install dependencies:

    python -m pipenv install

11. Run the application:

    python -m pipenv run python -m src.main
## Security
- MySQL generates a random password for the database user.
- Use expense_tracker_user instead of root in the application.
- Never commit real database passwords.
- The config/config.yaml file and database logs are excluded using .gitignore.

## Note

The initialization script can be run multiple times without duplicating test data.
WARNING: Running the script deletes all existing expenses and recreates the database.
Back up your data before running the script.