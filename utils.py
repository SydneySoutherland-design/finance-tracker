def get_valid_date():
    while True:
        date = input("Date (YYYY-MM-DD) : ").strip()  # asks the user for input
        parts = date.split("-") # separates the year, month, and date into elements
        if len(parts) == 3 and len(parts[0]) == 4 and all(p.isdigit() for p in parts): # validate format: must have 3 parts, 4-digit year, all numeric
            return date # output the date
        print("Invalid date format. Please use YYYY-MM-DD.") # prompt user to re-enter
    
def get_valid_amount():
    while True:
        try:
            amount = float(input("Amount: ").strip()) # takes a float from the user
            if amount <= 0: # checks if user input is less than or equal to 0
                print("Amount must be greater than 0. ") # prints if amount is less than 0
            else: # if it is not less than or equal to 0, do the next line of code
                return str(round(amount, 2)) # take the amount, turn it into a string and add 2 decimal places 
        except ValueError: #perform this if the user did not enter a valid amount
            print("Please enter a valid number. ")
                
        