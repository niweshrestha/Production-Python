from models.expense import Expense


class ShopExpense(Expense):

    def __init__(self, title, amount):
        super().__init__(title, amount, "Shop")