def checkevenodd(number): # Function is made to check if the number inputted is even or odd
    if number % 2 == 0: # The variable (user input) is ran through this equation to equate to even or odd
        return "The number is even." # If the equation amounts to 0 (which means it is even), return a message saying it's even
    else:
        return "The number is odd." # If not, then return a message saying it's odd

def main(): # Main function
    number = int(input("Give a number and we will tell if it is odd or even.: ")) # Takes the user input, turns it into an integer and assigns it to variable "number"
    result = checkevenodd(number) # The function is assigned to variable "result"
    print(result) # Prints the result from the function shown as even or odd

if __name__ == "__main__": # Makes sure that the code runs only when this file is run directly
    main() # Executes main function



   


