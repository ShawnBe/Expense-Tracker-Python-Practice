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
        if not self.expenses:
            print("No expenses yet")
        else:
            for expense in self.expenses:
                print(expense)

    def delete_expense(self, expense_id):
        for expense in self.expenses:
            if expense.expense_id == expense_id:
                self.expenses.remove(expense)
                return True
            return False

    def totals_by_category(self):
        category_totals = {}
        for expense in self.expenses:
            category_totals[expense.category] = category_totals.get(expense.category, 0) + expense.amount
        return category_totals


tracker = ExpenseTracker()
tracker.list_expenses()
tracker.add_expense("2026-11-10", 12.5, "Food", "Lunch")
tracker.add_expense("2026-11-10", 40.0, "Transport", "Bus pass")
print(tracker.totals_by_category())
print(tracker.delete_expense(1))
print(tracker.delete_expense(99))
tracker.list_expenses()