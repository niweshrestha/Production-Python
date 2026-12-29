import csv

from reports.base_report import ReportGenerator


class CSVReport(ReportGenerator):

    def generate(self, expenses):
        with open("expenses.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Title", "Amount", "Category"])

            for expense in expenses:
                writer.writerow([
                    expense.title,
                    expense.amount,
                    expense.category
                ])