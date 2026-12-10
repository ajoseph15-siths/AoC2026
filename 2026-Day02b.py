# Save the input file as a string called "waypoints"
file_path = 'input.txt'
with open(file_path, 'r') as file:
    waypoints = file.read()
# Add "r" as the starting point
waypoints = "r"+waypoints

### PART 1 ###

# Get the ruler that has the same starting letter as the first waypoint.
# It will determine the relative distances of each other possible waypoint (and thus the order of the waypoints).
def get_ruler(waypoint):
    ruler = ""
    match waypoint:
        case "r":
            ruler = "roygbv"
        case "o":
            ruler = "oygbvr"
        case "y":
            ruler = "ygbvro"
        case "g":
            ruler = "gbvroy"
        case "b":
            ruler = "bvroyg"
        case "v":
            ruler = "vroygb"
        case _:
            print("no match... weird!")
    return ruler

# given the two waypoints (start and end), returns the distance between them
def get_distance(first_waypoint, second_waypoint):
    # find the correct ruler to use based on the first waypoint letter
    ruler = get_ruler(first_waypoint)
    # then return the index of the second waypoint in the ruler; this is the distance
    distance = ruler.index(second_waypoint)
    # if the first and second waypoints are the same, the distance is calculated as 0
    # however, it should be 6. so... just set it to 6.
    if distance == 0:
        distance += 6
    return distance

# Start a sum to add up all of the distances
sum = 0

# Loop through the waypoints string, two characters at a time
# Adding each distance to the sum
def part_one(sum,instructions):
    for index in range(len(instructions)-1):
        # Get the first and second waypoints in the pair
        # These are the two points between which you will calculate the distance
        first_waypoint = instructions[index]
        second_waypoint = instructions[index + 1]
        # Add to the sum the distance between the waypoints
        sum += get_distance(first_waypoint,second_waypoint)
    return sum

print("Part one:",part_one(sum,waypoints))

### PART 2 ###

# 1. Make an empty string to hold the new ordered instructions.
new_instructions = ""

# 2. Get the first waypoint (the starting letter). It should always be "r"
first_waypoint = waypoints[0]

# 3. Because the instructions always start with "R", the order will always be the same
# therefore you don't need to get a ruler. It should always be rvbgyo
part_two_ruler = "rvbgyo"

# 4. Count how many of each waypoint are in the instructions, in the order of the part_two_ruler.
for x in part_two_ruler:
    # Then add that many of that waypoint to the END of the new string of instructions.
    new_instructions += waypoints.count(x) * x

print("Part two:",part_one(sum,new_instructions))
