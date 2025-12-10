## File: day1b.py
## Description: My solution to the second part of the first challenge of Advent of Code 2025
## Author: Yash Parikh

input_file = open("input2.txt", "r")
starting_location = 50
current_location = starting_location
zero_crossed = 0 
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
        print(line)
        zero_crossed = 0
        # Collect turning distance from input 
        distance = int(line[1:])
        # Increment if direction is R
        if (line[0] == "R"):
            zero_crossed = (current_location + distance) // 100
            current_location = (current_location + distance) % 100
        # Decrement if direction is L
        else:
            zero_crossed = -1 * ((current_location - distance) // 100)
            current_location = (100 + current_location - distance) % 100

        if (current_location == 0):
            password += 1
            if(zero_crossed > 0):
                password += zero_crossed - 1
        elif(zero_crossed > 0):
            password += zero_crossed
        
        print(current_location, zero_crossed, password)


print(password)
    
        

