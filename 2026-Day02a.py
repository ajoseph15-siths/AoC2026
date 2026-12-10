# Save the input file as a string called "waypoints"
file_path = 'input.txt'
with open(file_path, 'r') as file:
# Add "r" as the starting point
    waypoints = file.read()

# given the two waypoints (start and end), returns the distance between them
def get_distance(first_waypoint, second_waypoint):
    ruler = "roygbv"
    # find the correct ruler to use based on the first waypoint letter
    match first_waypoint:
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
def part_one(sum):
    for index in range(len(waypoints)-1):
        # Get the first and second waypoints in the pair
        # These are the two points between which you will calculate the distance
        first_waypoint = waypoints[index]
        second_waypoint = waypoints[index + 1]
        # Add to the sum the distance between the waypoints
        sum += get_distance(first_waypoint,second_waypoint)
    print("sum =",sum)

part_one(sum)
