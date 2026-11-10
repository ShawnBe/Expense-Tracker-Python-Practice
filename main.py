class Expense:
    def __init__ (self,id,date,amount,category,description):
        self.id = id
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description

    def __str__ (self):
        return f" #{self.id} | {self.date} | ${self.amount:.2f} | {self.category} | {self.description}"
        #return "test"

e = Expense(1, "2026-11-10", 12.5, "Food", "Lunch")
print(e)