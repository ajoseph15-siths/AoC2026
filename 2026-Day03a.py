# Create a list to hold the contents of the input file
tree_map = []

# Open the input file
# Strip any whitespaces from the line
# Append each line to the list tree_map
def open_file():
    with open("input.txt") as f:
        for x in f:
            tree_map.append(x.strip())
open_file()

def count_expanding_squares(row,col,tree_map):
    count = 0
    # print("Starting Point =",row,",",col)
    absolute_max_col = len(tree_map[0])-1
    absolute_max_row = len(tree_map)-1
    # print("Absolute maximum row:",absolute_max_row)
    # print("Absolute maximum column:",absolute_max_col)
    distance_to_right = absolute_max_col - col
    distance_to_bottom = absolute_max_row - row
    # print("Distance from point to the right side of the map:",distance_to_right)
    # print("Distance from point to the bottom of the map:", distance_to_bottom)
    # Calculate the range of the for loop (the smallest distance to an edge)
    min_distance = min(distance_to_bottom, distance_to_right) + 1
    # print("Min distance =",min_distance)
    for i in range(1,min_distance):
        # print("============================")
        # check to the right
        # print("Row=",row,"Col=",col,'i=',i)
        top_right_corner = tree_map[row][col + i]
        # print("Top right corner =",top_right_corner)
        # check below
        bottom_left_corner = tree_map[row + i][col]
        # print("Bottom left corner =",bottom_left_corner)
        # check to the right and below
        bottom_right_corner = tree_map[row + i][col + i]
        # print("Bottom right corner =",bottom_right_corner)
        if top_right_corner == "#" and bottom_left_corner =="#" and bottom_right_corner == "#":
            # print("SQUARE")
            count += 1
    # print("Number of squares emanating from this top right corner = ",count)
    return count

# Loop through each row and column, except the last ones
# (since squares can't start in the last row or column)
def part_one(tree_map,square_count):
    for row in range(len(tree_map)-1):
        for col in range(len(tree_map)-1):
            # print("=========================")
            # print(row,",",col)
            # check if there's a tree
            if tree_map[row][col] == "#":
                # print("Found tree")
                # check expanding squares from this point
                square_count += count_expanding_squares(row,col, tree_map)
    print("Part One:",square_count)
    return square_count

part_one(tree_map,0)