import sys
import math

# testing: /home/jason/dev/advent-of-code-2026/day6/ex1 1

def parse_line(line: str):
    lhs, right = line.split("-")
    rhs = right.split(',')
    return lhs, rhs

def part1(file_name):
    light_dict = dict()
    with open(file_name) as file:
        for line in file:
            line = line.strip()
            lhs, rhs = parse_line(line)
            for num in rhs:
                if not lhs in light_dict:
                    light_dict[lhs] = [num]
                else:
                    light_dict[lhs].append(num)
                if not num in light_dict:
                    light_dict[num] = [lhs]
                else:
                    light_dict[num].append(lhs)

    # find four corners
    four_corners = []
    for light in light_dict.keys():
        if len(light_dict[light]) == 2:
            four_corners.append(light)

    visited_lights = []
    current_lights = four_corners

    while(len(current_lights) > 0):
        # traverse one step in the graph
        light = current_lights.pop(0)
        if light in visited_lights:
            continue
        neighbors = light_dict[light]
        current_lights.extend(neighbors)
        visited_lights.append(light)

    print(visited_lights[-1])

def part2(file_name):
    light_dict = dict()
    with open(file_name) as file:
        for line in file:
            line = line.strip()
            lhs, rhs = parse_line(line)
            for num in rhs:
                if not lhs in light_dict:
                    light_dict[lhs] = [num]
                else:
                    light_dict[lhs].append(num)
                if not num in light_dict:
                    light_dict[num] = [lhs]
                else:
                    light_dict[num].append(lhs)

    # find four corners
    four_corners = []
    for light in light_dict.keys():
        if len(light_dict[light]) == 2:
            four_corners.append(light)

    visited_lights = []
    current_lights = [[four_corners[0], [tuple([0,0])]]]
    known_coords = dict()
    known_coords[tuple([0,0])]

    # TODO: we arbitrarly chose a corner to be [0,0] (bottom left corner)
    # from there, we choose which neighbor is up, and which is right
    # then, we figure out the potential coords of each subsequent neighbor,
    # removing options when multple give matches?
    while(len(current_lights) > 0):
        # traverse one step in the graph
        light, coords = current_lights.pop(0)
        neighbors = light_dict[light]
        current_lights.extend(neighbors)
        visited_lights.append(light)

    print(visited_lights[-1])
   
if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")