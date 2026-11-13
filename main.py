import csv

class Expense:
    def __init__ (self, expense_id, date, amount, category, description):
        self.expense_id = expense_id
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def __str__ (self):
        return f"#{self.expense_id} | {self.date} | ${self.amount:.2f} | {self.category} | {self.description}"

    def to_dict (self):
        return {'expense_id':self.expense_id, 
                'date':self.date, 
                'amount':self.amount, 
                'category':self.category, 
                'description':self.description }


class ExpenseTracker:
    def __init__ (self,filename="expenses.csv"):
        self.expenses = []
        self.next_id = 1
        self.filename = filename
        self.headers = ['expense_id','date','amount','category','description']
        self.load()

    def add_expense(self, date, amount, category, description):
        self.expenses.append(Expense( self.next_id, date, amount, category, description))
        self.next_id += 1
        self.save()
        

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
                self.save()
                return True
        return False

    def totals_by_category(self):
        category_totals = {}
        for expense in self.expenses:
            category_totals[expense.category] = category_totals.get(expense.category, 0) + expense.amount
        return category_totals

    def save(self):
        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.headers)
            writer.writeheader()
            for expense in self.expenses:
                writer.writerow(expense.to_object())

    def load(self):
        self.expenses=[]
        try:
            with open(self.filename, mode='r', newline='', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    if int(row['expense_id']) >= self.next_id:
                        self.next_id = int(row['expense_id']) + 1
                    self.expenses.append(Expense(int(row["expense_id"]),row["date"],float(row["amount"]),row["category"],row["description"]))
        except FileNotFoundError:
            with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file,fieldnames=self.headers)
                writer.writeheader()

# tracker = ExpenseTracker()
# tracker.add_expense("2026-11-10", 12.5, "Food", "Lunch")
# tracker.add_expense("2026-11-10", 40.0, "Transport", "Bus pass")
# tracker.list_expenses()

tracker = ExpenseTracker()
tracker.list_expenses()
tracker.add_expense("2026-11-11", 8.0, "Food", "Coffee")
tracker.list_expenses()