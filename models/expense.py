class Expense:

    def __init__(self, title, amount, category):
        # Validate the data before storing it
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Expense title cannot be empty")

        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Amount must be a number")

        if amount < 0:
            raise ValueError("Amount cannot be negative")

        if not isinstance(category, str) or not category.strip():
            raise ValueError("Expense category cannot be empty")

        self.title = title.strip()
        self.amount = amount
        self.category = category.strip()

    def __str__(self):
        return f"{self.category}: {self.title} cost Rs. {self.amount}"

    def display(self):
        print(
            f"Title: {self.title} | "
            f"Amount: {self.amount} | "
            f"Category: {self.category}"
        )

    def update_amount(self, new_amount) -> None:
        if not isinstance(new_amount, (int, float)) or isinstance(new_amount, bool):
            raise TypeError("Amount must be a number")

        if new_amount < 0:
            raise ValueError("Amount cannot be negative")

        self.amount = new_amount

