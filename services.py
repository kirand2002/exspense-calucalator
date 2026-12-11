
from model import Expense
from database import get_connection


class ExpenseManager:

    def add_expense(self, expense: Expense) -> bool:

        connection = get_connection()

        try:
            connection.execute(
                """
                INSERT INTO expenses
                (id, title, category, amount, date)
                VALUES (?, ?, ?, ?, ?)
                """,
                (
                    expense.id,
                    expense.title,
                    expense.category,
                    expense.amount,
                    expense.date
                )
            )

            connection.commit()
            return True

        except Exception as error:
            print("Error:", error)
            return False

        finally:
            connection.close()

    def view_expenses(self) -> list[dict]:

        connection = get_connection()

        try:
            cursor = connection.execute(
                "SELECT * FROM expenses ORDER BY id"
            )

            return [dict(row) for row in cursor.fetchall()]

        finally:
            connection.close()

    def update_expense(
        self,
        expense_id: int,
        new_amount: float
    ) -> bool:

        connection = get_connection()

        try:
            cursor = connection.execute(
                """
                UPDATE expenses
                SET amount = ?
                WHERE id = ?
                """,
                (new_amount, expense_id)
            )

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def delete_expense(self, expense_id: int) -> bool:

        connection = get_connection()

        try:
            cursor = connection.execute(
                "DELETE FROM expenses WHERE id = ?",
                (expense_id,)
            )

            connection.commit()
            return cursor.rowcount > 0

        finally:
            connection.close()

    def calculate_total(self) -> float:

        connection = get_connection()

        try:
            cursor = connection.execute(
                "SELECT SUM(amount) FROM expenses"
            )

            return cursor.fetchone()[0] or 0.0

        finally:
            connection.close()
