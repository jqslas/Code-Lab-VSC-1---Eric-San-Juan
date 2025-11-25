dictionary = {} # Dictionary is left empty to store the user input                                   

dictionary["name"] = input("Enter your name: ") # Takes the input of the user's name and stores it in the dictionary 

while True: # While loop is used to take the user's age safely
    try: # Try is used so the it'll execute the code
        dictionary["age"] = int(input("Enter your age: ")) # Takes the input of the user's age and converts it into an integer and stores it in the dictionary
        break # Break the loop when conditions are met
    except ValueError: # ValueError is used when the input is not a valid integer/input
        print("Wrong value, please enter a number.") # Tells the user to put a new value when ValueError is triggered by an invalid input

dictionary["hometown"] = input("Enter your hometown: ")  # Takes the input of the user's hometown and stores it in the dictionary
# Print the collected information in the dictionary by the user on different lines using \n
print("Your name is: " + dictionary["name"] + "\n" +  "Your age is: " + str(dictionary["age"]) + "\n" + "Your hometown is: " + dictionary["hometown"] + "\n")