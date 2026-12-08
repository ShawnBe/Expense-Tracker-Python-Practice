import csv
import math
from datetime import datetime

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

    def format_totals_by_category(self):
        category_totals = self.totals_by_category()
        if not category_totals:
            print('There are no expenses')
        else:
            for category, amount in category_totals.items():
                print(f'{category} - ${amount:.2f}')

    # Writes the expenses from the array to a csv file
    def save(self):
        with open(self.filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=self.headers)
            writer.writeheader()
            for expense in self.expenses:
                writer.writerow(expense.to_dict())
        #self.load()

    # Loads the expenses from the csv file to the expenses array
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

def run_menu():
    tracker = ExpenseTracker()
    while True:
        try:
            print("\n1. Add expense \n2. List expenses \n3. Delete expense \n4. Show totals by category \n5. Quit")
            user_input = input("\nPlease enter an option 1-5 from the menu above : ")
            if 1 <= int(user_input) <= 5:
                if int(user_input) == 5:
                    break
                else:
                    route_input(int(user_input),tracker)
            else:
                raise ValueError('Input Out of range') 
        except ValueError:
            print('You entered an invalid option, please use the options below')


def route_input(selected_option, tracker):
    match selected_option:
        case 1:
            #Add a new expense
            user_input_expense(tracker)
        case 2:
            #List Expenses
            print('\n*****--  List of Expenses. --*****\n')
            tracker.list_expenses()
            print('\n --End of List-- \n')
        case 3:
            #Delete Expense
            delete_id = user_input_delete()
            is_deleted = tracker.delete_expense(delete_id)
            if is_deleted:
                print('Expense deleted.')
            else:
                print('No matching expense id found.')
        case 4:
            print('\n*****--  Totals by Category. --*****\n')
            tracker.format_totals_by_category()
            print('\n --End of Totals-- \n')
        case _:
            print("Invalid Selection")

def user_input_delete():
    is_id_valid = False
    while not is_id_valid:
        delete_id = input('Please enter the id of the expense to delete : ')
        try:
            delete_id = int(delete_id)
            if delete_id < 1:
                raise ValueError()
            return delete_id
        except ValueError:
            print('The id must be a positive integer.')


def user_input_expense(tracker):
    is_date_valid = False
    is_amount_valid = False
    expense_date = ""
    amount = -1.0
    category = ""
    description = ""
    while not is_date_valid:
        expense_date = input('Enter the date in the format YYYY-MM-DD : ')
        is_date_valid = validate_date(expense_date)
    expense_date = datetime.strptime(expense_date,"%Y-%m-%d")
    expense_date = expense_date.strftime("%Y-%m-%d")
    while not is_amount_valid:
        amount = input('Enter the expense amount (Must be greater than 0) : ')
        is_amount_valid = validate_amount(amount)
    while not category:
        category = input('Enter the Category (Cannot be empty) : ').strip()
    while not description:
        description = input('Enter the Description (Cannot be empty) : ').strip()

    amount = float(amount)
    tracker.add_expense(expense_date,amount,category,description)
    print('\nExpense Added\n')


def validate_date(expense_date):
    DATE_FORMAT = "%Y-%m-%d"
    try:
        expense_date = datetime.strptime(expense_date,DATE_FORMAT)
        return True
    except ValueError:
        return False

def validate_amount(amount):
    try:
        value = float(amount)
        return value > 0 and math.isfinite(value) 
    except (ValueError, TypeError):
        return False

def main():
    run_menu()


if __name__ == "__main__":
   main()







#get_user_input()
#main()

# tracker = ExpenseTracker()
# tracker.add_expense("2026-11-10", 12.5, "Food", "Lunch")
# tracker.add_expense("2026-11-10", 40.0, "Transport", "Bus pass")
# tracker.list_expenses()

#tracker = ExpenseTracker()
#tracker.list_expenses()
#tracker.add_expense("2026-11-11", 8.0, "Food", "Coffee")
#tracker.list_expenses()