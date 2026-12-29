from models.food_expense import FoodExpense
from models.shop_expense import ShopExpense
from models.transport_expense import TransportExpense
from reports.console_report import ConsoleReport
from reports.csv_report import CSVReport
from services.expense_manager import ExpenseManager

manager = ExpenseManager()

lunch = FoodExpense("Lunch", 250)
bus = TransportExpense("Bus", 50)
dinner = FoodExpense("Dinner", 300)
tshirt = ShopExpense("Tshirt", 1200)

manager.add_expense(lunch)
manager.add_expense(bus)
manager.add_expense(dinner)
manager.add_expense(tshirt)

print("All expenses:")

for expense in manager.get_all_expenses():
    print(expense)

print("\nTotal:", manager.calculate_total())

print("\nFood expenses:")

for expense in manager.filter_by_category("Food"):
    print(expense)

print("\nLet's remove:", lunch)

print("\nRemoving lunch:", manager.remove_expense(lunch))

print("New total:", manager.calculate_total())

reports = [
    ConsoleReport(),
    CSVReport()
]

for report in reports:
    report.generate(manager.get_all_expenses())