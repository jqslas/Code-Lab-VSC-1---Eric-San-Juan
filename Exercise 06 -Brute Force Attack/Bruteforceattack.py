correctpassword = "12345" # Assigns a fixed correct password (12345) to variable "maxinputs"
maxinputs = 5 # Assigns the max amount of attempts to variable "maxinputs"
attempts = 0 # Set a variable for the amount of attempts made (will add on later)

while attempts < maxinputs: # Sets a condition where it loops until the user finishes all the attempts
    userinput = input("Enter Password:\n") # Takes the user input for the password
    attempts += 1 # Adds 1 to the attempt counter each time the user enters a password
    if userinput == correctpassword: # Checks if the input entered by the user is correct
        print("Access Granted.") # Prints when conditions are met
        break # Loop stops when the password is correct
    else: # If the input isn't correct
        remaining = maxinputs - attempts # Calculates the rmemaining amount of attempts and assigns it to variable "remaining"
        if remaining > 0: # If there are still remaining attempts, it enables the user to have another input
            print(f"Incorrect Password, You Have {remaining} Attempt(s) Left.") # Shows the user the amount of attempts lefts
        # If there are no more remaining attempts, the user cannot input anymore
        else:
            print("You Have Run Out of Attempts, Account is Locked.")


    


