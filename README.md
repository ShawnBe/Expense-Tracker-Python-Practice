# Expenses CLI

A simple command-line expense list that saves your expenses and shows totals by category

## Features

- Add, list and delete expenses
- Expenses are saved to a .csv for persistent storage
- Input validation, so bad entries don't crash the program
- Show spending totals by category

## Requirements

- Python 3.10 or newer

## How to run

```
python3 main.py
```

On Windows, use `python main.py`.

## Example session

```
1. Add expense
2. List expenses
3. Delete expense
4. Show totals by category
5. Quit

Please enter an option 1-5 from the menu above : 1
Enter the date in the format YYYY-MM-DD : 2026-10-10
Enter the expense amount (Must be greater than 0) : 15.00
Enter the Category (Cannot be empty) : Entertainment
Enter the Description (Cannot be empty) : Cinema Ticket

Expense Added

1. Add expense
2. List expenses
3. Delete expense
4. Show totals by category
5. Quit

Please enter an option 1-5 from the menu above : 2

*****--  List of Expenses. --*****

#1 | 2020-10-10 | $5.00 | Food | Hot Dog
#2 | 2045-09-08 | $5.00 | Food | Doubles
#3 | 2020-10-03 | $12.00 | Groceries | Apples
#4 | 2025-08-08 | $6.00 | Groceries | Chicken
#5 | 2010-10-10 | $10.00 | Music | Fleetwood Mac CD
#6 | 2020-10-10 | $15.00 | Entertainment | Cinema Ticket
#7 | 2010-10-10 | $20.00 | Food | KFC
#8 | 2010-01-03 | $15.00 | Entertainment | Arcade
#9 | 2010-10-23 | $25.00 | Testing | Test

 --End of List-- 

 1. Add expense
2. List expenses
3. Delete expense
4. Show totals by category
5. Quit

Please enter an option 1-5 from the menu above : 3
Please enter the id of the expense to delete : 9
Expense deleted.

1. Add expense 
2. List expenses 
3. Delete expense 
4. Show totals by category 
5. Quit

Please enter an option 1-5 from the menu above : 4

*****--  Totals by Category. --*****

Food - $30.00
Groceries - $18.00
Music - $10.00
Entertainment - $30.00

 --End of Totals-- 


1. Add expense 
2. List expenses 
3. Delete expense 
4. Show totals by category 
5. Quit

Please enter an option 1-5 from the menu above : 5

```

## Data storage

Expenses are stored in `expenses.csv` in the project folder. The file is created automatically on first run and is excluded from Git.

## What I learned

I built this project to restart some coding practice in python, I learned loops, file handling and catching errors and exceptions. 
I learned writing and reading to a file.