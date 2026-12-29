from reports.base_report import ReportGenerator


class ConsoleReport(ReportGenerator):

    def generate(self, expenses):
        print("------ Expense Report ------")

        for expense in expenses:
            print(expense)

        print("----------------------------")