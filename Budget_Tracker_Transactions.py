# This is where the data will be stored and referenced for user expenses.
# Dictionaries will be used for the categories - Tuples (Ex: Rent, Restaurant Food, Car, Car Ins, Gas, Phone Bill, Electric-Utility, Gas-Utility, Groceries, Subcriptions, Savings, etc.) 

class Transaction:
    def __init__(self, name: str, amount: float, category: str, type: (income or expense), date: str) -> None:
        self.name = name
        self.amount = amount
        self.category = category
        self.type = type
        self.date = date 
        
        
        
        
# This is where the data will be stored and referenced for user income. 
# Dictionaries will be used for the categories - Tuples (Ex: Full-Time Job, Part-Time Job, Side Hustle, Savings Interest, Partner's Income, Etc.)



class Transaction:
    def __init__(self, name: str, amount: float, category: str, type: [income or expense], date: str) -> None:
        self.name = name
        self.amount = amount
        self.category = category
        self.type = type
        self.date = date 