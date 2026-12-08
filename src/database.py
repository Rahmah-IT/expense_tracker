from pathlib import Path

import mysql.connector
import yaml


class Database:

    def __init__(self):
        config_path = Path(__file__).resolve().parent.parent / "config" / "config.yaml"

        with open(config_path, "r") as file:
            self.config = yaml.safe_load(file)["database"]

    def connect(self):
        return mysql.connector.connect(**self.config)
    def save_expense(self, date, category, amount, description):
        connection = self.connect()
        cursor = connection.cursor()

        try:
            cursor.execute(
                "INSERT IGNORE INTO categories (name) VALUES (%s)",
                (category,)
            )

            cursor.execute(
                "SELECT category_id FROM categories WHERE name = %s",
                (category,)
            )

            category_id = cursor.fetchone()[0]

            cursor.execute(
                """INSERT INTO expenses
                (category_id, amount, date, description)
                VALUES (%s, %s, %s, %s)""",
                (category_id, amount, date, description)
            )

            connection.commit()

        finally:
            cursor.close()
            connection.close()
    def load_expenses(self):
        connection = self.connect()
        cursor = connection.cursor(dictionary=True)

        try:
            cursor.execute("""
                SELECT expenses.date,
                       categories.name AS category,
                       expenses.amount,
                       expenses.description
                FROM expenses
                JOIN categories
                ON expenses.category_id = categories.category_id
            """)

            return cursor.fetchall()

        finally:
            cursor.close()
            connection.close()
if __name__ == "__main__":
    db = Database()
    connection = db.connect()
    print("Database connected successfully!")
    connection.close()