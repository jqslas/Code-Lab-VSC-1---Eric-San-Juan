dictionary = { # Storing the countries as keys and the capitals as values in the dictionary
    "France": "Paris",
    "Germany": "Berlin",
    "Italy": "Rome",
    "Spain": "Madrid",
    "Portugal": "Lisbon",
    "Netherlands": "Amsterdam",
    "Belgium": "Brussels",
    "Sweden": "Stockholm",
    "Norway": "Oslo",
    "Denmark": "Copenhagen",
}
# For loop is used to loop through all the countries, the dictionary keys and values are assigned to variables "country" and "capital"
for country, capital in dictionary.items(): 
    answer = input(f"What is the capital of {country}?: ") # Asks the user the capital of the country and takes their input, assigning it to variable "answer"
    if answer.lower() == capital.lower(): # Turns the input and variable into lowercase for easy comparison, and conditions whether or not they both match
        print("Correct!\n") # The input matches the variable, and prints "Correct" to show the user.
    else:
        print(f"Wrong, the answer is {capital}.\n") # Used to print the feedback to show the user that the answer was incorrect



