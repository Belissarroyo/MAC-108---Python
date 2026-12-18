# Budget Tracker Project
# This is where the main code will be written, Income/Expenses will be referenced from Budget_Tracker_Transactions.py file.
#Currency Exchange API will be referenced from Budget_Tracker_API.py file.

# Name main function to run program and call functions from other files. 

def main():
    print("Welcome to Belissa's Budget Tracker App! \^_^/")
    
    # Run function asking the user to input their income/expenses - Lists.
    user_expense = []
    user_income = []
    # Store/Write the data in the appropriate file based on user input for type.
    save_data(user_expense, user_income)
    # Return/Read the summary of data. Calculate totals & remaining balance.
    
    # DISPLAY TO USER!! DO NOT FORGET! DOES NOT PRINT ITSELF!
    pass

# Define sub-functions to be called in main().

def user_income():
    input("\nPlease enter your income: (One at a time)")
    pass

def user_expense():
    expense_name =input("\nEnter your expense name: (One at a time)")
    expense_amount = float(input("\nEnter expense amount: $..."))
    
    pass 


# Run main function - typing: main() will not be sufficient.
# To avoid running the entire main() function every time the file is imported, use conditional statement:
# Only if name == "__main__" will the main function run in this file only.

if __name__ == "__main__":
    main()
# Will no longer run the main() function when file is imported into another file in the future. 
# This goes after defining the main() function.