import statistics

# Create a list to hold the contents of the input file
my_list = []

# Open the input file
# Strip any whitespaces from the line
# Append each line to the list myList
def open_file():
    with open("input.txt") as f:
        for x in f:
            my_list.append(int(x.strip()))

open_file()

# 1. Make a list to contain the three most frequent numbers
# These will be multiplied to find the answer for Part 1
# In hindsight, you don't need to make the modes list.
# You could just make a variable for the product and set it to 1
# Then set the product equal to itself times each "current_mode"
modes = []

for x in range(3):
    # 2. Find the mode of the data
    current_mode = statistics.mode(my_list)

    # 3. Add the mode to the list of modes
    modes.append(current_mode)

    # 4. Remove every instance of the mode from the list
    while current_mode in my_list:
        my_list.remove(current_mode)

# 5. Multiply the three numbers in my_list
product = 1
for number in modes:
    product = product * number
    print(product)
