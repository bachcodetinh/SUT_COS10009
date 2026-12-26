# 2. Capital Quiz

# Write a program that creates a dictionary containing the U.S. states as keys, 
# and their capitals as values. 
# (Use the Internet to get a list of the states and their capitals.) 
# The program should then randomly quiz the user by displaying the name 
# of a state and asking the user to enter that state’s capital. 
# The program should keep a count of the number of correct and incorrect responses. 
# (As an alternative to the U.S. states, 
# the program can use the names of countries and their capitals.)
import random

states_and_capital = {
    "Alabama" : "Montgomery",
    "Alaska" : "Juneau",
    "Arizona" : "Phoenix",
    "Arkansas" : "Little Rock",
    "California" : "Sacramento",
    "Colorado" : "Denver",
    "Connecticut" : "Hartford",
    "Delaware" : "Dover",
    "Florida" : "Tallahassee",
    "Georgia" : "Atlanta",
    "Hawaii" : "Honolulu",
    "Idaho" : "Boise",
    "Illinois" : "Springfield",
    "Indiana" : "Indianapolis",
    "Iowa" : "Des Moines",
    "Kansas" : "Topeka",
    "Kentucky" : "Frankfort",
    "Louisiana" : "Baton Rouge",
    "Maine" : "Augusta",
    "Maryland" : "Annapolis",
    "Massachusetts" : "Boston",
    "Michigan" : "Lansing",
    "Minnesota" : "Saint Paul",
    "Mississippi" : "Jackson",
    "Missouri" : "Jefferson City",
    "Montana" : "Helena",
    "Nebraska" : "Lincoln",
    "Nevada" : "Carson City",
    "New Hampshire" : "Concord",
    "New Jersey" : "Trenton",
    "New Mexico" : "Santa Fe",
    "New York" : "Albany",
    "North Carolina" : "Raleigh",
    "North Dakota" : "Bismarck",
    "Ohio" : "Columbus",
    "Oklahoma" : "Oklahoma City",
    "Oregon" : "Salem",
    "Pennsylvania" : "Harrisburg",
    "Rhode Island" : "Providence",
    "South Carolina" : "Columbia",
    "South Dakota" : "Pierre",
    "Tennessee" : "Nashville",
    "Texas" : "Austin",
    "Utah" : "Salt Lake City",
    "Vermont" : "Montpelier",
    "Virginia" : "Richmond",
    "Washington" : "Olympia",
    "West Virginia" : "Charleston",
    "Wisconsin" : "Madison",
    "Wyoming" : "Cheyenne"
}

state_list = list(states_and_capital.keys())

def quiz():
    state = random.choice(state_list)
    answer = input(f"What is the capital of {state}: ")
    if answer.strip().lower() == states_and_capital[state].strip().lower():
        mark = 1
    else:
        mark = 0
    return mark

def main():
    correct = 0
    wrong = 0 
    print("Welcome to the Capital quiz!")
    cont = input("Do you want to answer 1 question(y/n): ")
    while cont.lower() != "n": 
        mark = quiz()
        if mark == 1:
            correct += 1
        else: 
            wrong += 1
        cont = input("Do you want to answer 1 question(y/n): ")

    print(f"Total correct answers: {correct}\nTotal wrong answers: {wrong}")
    print("Goodbye!")

if __name__ == "__main__":
    main()
