## File: day2a.py
## Description: My solution to the first part of the second challenge of Advent of Code 2025
## Author: Yash Parikh

input_file = open("input.txt", "r")
invalid_ID_sum = 0
id_range_string = []

# create list of ranges
for line in input_file:
    id_range_string.append(line)
id_range_list = id_range_string[0].split(",")

# iterate through ranges to compute sum
for current_range in id_range_list:
    start_id = int(current_range.split("-")[0])
    end_id = int(current_range.split("-")[1])
    current_id_range = range(start_id, end_id + 1)

    for current_id in current_id_range:
        current_id_len = len(str(current_id))
        if(current_id_len % 2 == 0):
            if(str(current_id)[:current_id_len//2] == str(current_id)[current_id_len//2:]):
                invalid_ID_sum += current_id

print(invalid_ID_sum)
