monthdays = { # Stores the month as the key and the number of days as the value in the dictionary
    1: 31,
    2: 28,
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31,
}

month = int(input("Enter month number: ")) # Takes the users input, stores it as an integer and is assigned to variable "month"
if month >= 1 and month <= 12: # Checks if the number entered is a valid number (between 1-12)
    if month == 2: # Sets a condition only for February (2) to check if it is a leap year
        leapyear = input("Is it a leap year? (yes/no): ").lower() # Takes the users input of yes and no, turns it into lowercase for ease and assigns it to variable "leapyear"
        # If the user says yes, it prints 29 days for a Leap Year, if they say no, it prints 28 days for a non-Leap year
        if leapyear == "yes": 
            print("Number of days: 29")
        else:
            print("Number of days: 28")
    else: # For the rest of the months, it prints normally as assigned in the dictionary
        print(f"Number of days: {monthdays[month]}")
else: # If the user input is not in the range of 1-12, an error message is printed.
    print("Invalid month number.")


