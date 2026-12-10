import statistics

# 1. Create a list to hold the contents of the input file
my_list = []

# Open the input file
# Strip any whitespaces from the line
# Append each line to the list myList
def open_file():
    with open("input.txt") as f:
        for x in f:
            my_list.append(int(x.strip()))

open_file()

# 2. Find the number of unique numbers in the list and
# subtract three (this is the number of times you need to remove the mode)
number_of_iterations = len(set(my_list)) - 3

for x in range(number_of_iterations):
    # 3. Find the mode of the data
    current_mode = statistics.mode(my_list)

    # 4. Remove every instance of the mode from the list
    while current_mode in my_list:
        my_list.remove(current_mode)

# 5. Make the list into a set (no duplicates)
unique_list = set(my_list)

# 6. Multiply the three numbers in my_list
product = 1
for number in unique_list:
    product = product * number
    print(product)
