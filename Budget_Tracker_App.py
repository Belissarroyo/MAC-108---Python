# Budget Tracker Project
# This is where the main code will be written, Income/Expenses will be referenced from Budget_Tracker_Transactions.py file.
#Currency Exchange API will be referenced from Budget_Tracker_API.py file.

# Import required libraries and files for the Budget Tracker App.
import requests
# May need to change interpreter path to the one including tutorial_env if issues arise with requests library.
import json
from datetime import datetime
from Budget_Tracker_Transactions import Transaction

# Set predefined categories for income and expenses.

Income_Categories = (
    "Full-Time Job",
    "Bonus/Commission",
    "Side Hustle",
    "Event/Gifted Money",
    "Savings Acct Interest",
    "Partner's Income",
)

Expense_Categories = (
    "Rent",
    "Food", 
# Will need to break down into subcategories/allow user to input descriptions for each expense. (Ex: Restaurant, Groceries, etc.)
    "Car Expenses",
    "Utilities", 
# input descriptions will specify which utility (Ex: Electric, Gas, Water, Trash, etc.)
    "Services/Subs",
    "Savings",
    "Self-Care",
    "Emergencies",
    "Misc.",
)

# Name main function to run program and call functions from other files. 

def main():
    print("Welcome to Belissa's Budget Tracker App! \^_^/")
    
    # Run function asking the user to input their income/expenses - Lists.
    user_expense = []
    user_income = []
    # Store/Write the data in the appropriate file based on user input for type.
    save_transactions(user_expense, user_income)
    # Return/Read the summary of data. Calculate totals & remaining balance.
    
    # DISPLAY TO USER!! DO NOT FORGET! DOES NOT PRINT ITSELF!
    pass

# Define sub-functions to be called in main().

def user_income():
    income_name =input("\nEnter Income description:")
    income_amount = float(input("\nEnter income amount: $..."))
    pass


def user_expense():
    expense_name =input("\nEnter Expense name: (One at a time)")
    expense_amount = float(input("\nEnter expense amount: $..."))
    
    pass 

def save_transactions(user_expense, user_income):
    pass
# Run main function - typing: main() will not be sufficient.
# To avoid running the entire main() function every time the file is imported, use conditional statement:
# Only if name == "__main__" will the main function run in this file only.

if __name__ == "__main__":
    main()
# Will no longer run the main() function when file is imported into another file in the future. 
# This goes after defining the main() function.