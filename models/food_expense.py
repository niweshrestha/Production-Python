from models.expense import Expense


class FoodExpense(Expense):

    def __init__(self, title, amount):
        super().__init__(title, amount, "Food")