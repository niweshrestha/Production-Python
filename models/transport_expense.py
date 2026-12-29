from models.expense import Expense


class TransportExpense(Expense):
    
    def __init__(self, title, amount):
        super().__init__(title, amount, "Transport")