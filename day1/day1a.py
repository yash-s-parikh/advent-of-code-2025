## File: day1a.py
## Description: My solution to the first part of the first challenge of Advent of Code 2025
## Author: Yash Parikh

input_file = open("input.txt", "r")
starting_location = 50
current_location = starting_location
password = 0
# Iterate through each line of the input file
# and perform the listed operation
for line in input_file:
    # Error checking in input
    if ( not (line[0] == "R" or line[0] == "L") ):
        print("Input invalid!")
        exit()
    # Input is fine; process
    else:
        # Collect turning distance from input 
        distance = int(line[1:])
        # Increment if direction is R
        if (line[0] == "R"):
            current_location = (current_location + distance) % 100
        # Decrement if direction is L
        else:
            current_location = (100 + current_location - distance) % 100
            
        if (current_location == 0):
            password += 1

print(password)
    
        
