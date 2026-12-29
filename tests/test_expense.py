import pytest
from models.expense import Expense
from services.expense_manager import ExpenseManager


def test_create_expense():
    expense = Expense("Lunch", 250, "Food")

    assert expense.title == "Lunch"
    assert expense.amount == 250
    assert expense.category == "Food"

def test_negative_amount():
    with pytest.raises(ValueError):
        Expense("Luncha", -250, "Food")

def test_empty_title():
    with pytest.raises(ValueError):
        Expense("", 250, "Food")

def test_update_amount():
    expense = Expense("Lunch", 250, "Food")

    expense.update_amount(300)

    assert expense.amount == 300

def test_calculate_total():
    manager = ExpenseManager()

    manager.add_expense(Expense("Lunch", 250, "Food"))
    manager.add_expense(Expense("Bus", 50, "Transport"))

    assert manager.calculate_total() == 300