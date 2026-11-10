class Expense:
    def __init__ (self, expense_id, date, amount, category, description):
        self.expense_id = expense_id
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def __str__ (self):
        return f"#{self.expense_id} | {self.date} | ${self.amount:.2f} | {self.category} | {self.description}"


class ExpenseTracker:
    def __init__ (self):
        self.expenses = []
        self.next_id = 1

    def add_expense(self, date, amount, category, description):
        self.expenses.append(Expense( self.next_id, date, amount, category, description))
        self.next_id += 1

    def list_expenses(self):
        if len(self.expenses) == 0:
            print("No expenses yet")
        else :
            for expense in self.expenses:
                print(f"{expense}")


tracker = ExpenseTracker()
tracker.list_expenses()
tracker.add_expense("2026-11-10", 12.5, "Food", "Lunch")
tracker.add_expense("2026-11-10", 40.0, "Transport", "Bus pass")
tracker.list_expenses()