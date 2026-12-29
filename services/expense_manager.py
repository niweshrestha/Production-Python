class ExpenseManager:

    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def get_all_expenses(self) -> list[dict]:
        return self.expenses.copy()

    def calculate_total(self):
        total = 0

        for expense in self.expenses:
            total += expense.amount

        return total

    def filter_by_category(self, category: str):
        return [
            expense for expense in self.expenses
            if expense.category.strip().lower() == category.strip().lower()
        ]

    def remove_expense(self, expense):
        if expense in self.expenses:
            self.expenses.remove(expense)
            return True

        return False