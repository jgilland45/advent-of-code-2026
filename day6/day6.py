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
    current_lights = [four_corners[0]]
    light_coords = dict()
    claimed_coords = dict()

    # add bottom corner
    light_coords[four_corners[0]] = [[0,0]]
    claimed_coords[tuple([0,0])] = True

    # TODO: we arbitrarly chose a corner to be [0,0] (bottom left corner)
    # from there, we choose which neighbor is up, and which is right
    # then, we figure out the potential coords of each subsequent neighbor,
    # removing options when multple give matches?
    while(len(current_lights) > 0):
        # traverse one step in the graph
        light = current_lights.pop(0)
        if light in visited_lights:
            continue
        coords = light_coords[light]
        # first time only
        if coords[0] == [0,0]:
            neighbors = [light_dict[light][0], light_dict[light][1]]
            current_lights.extend(neighbors)
            visited_lights.append([0,0])
            light_coords[light_dict[light][0]] = [[0,1]]
            light_coords[light_dict[light][1]] = [[1,0]]
            claimed_coords[tuple([0,1])] = True
            claimed_coords[tuple([1,0])] = True
        else:
            # iterate through possibilities
            new_coords = []
            for c in coords:
                new_coord = [c[0] + 1, c[1]]
                new_coords.append(new_coord)
                new_coord = [c[0], c[1] + 1]
                new_coords.append(new_coord)
                #dedupe new_coords
                new_coords = list(map(list, dict.fromkeys(map(tuple, new_coords))))
            
            neighbor_lights = light_dict[light]
            # TODO: early return for lights we've already 100% figured out?
            for l in neighbor_lights:
                # we haven't gotten coords for this light
                if l not in light_coords:
                    replace_coords = []
                    for nc in new_coords:
                        if tuple(oc) not in claimed_coords:
                            replace_coords.append(oc)
                    light_coords[l] = replace_coords
                    if len(replace_coords) == 1:
                        claimed_coords[tuple(replace_coords[0])] = True
                # we 100% know this light's coords
                elif len(light_coords[l]) == 1:
                    continue
                # we don't exactly know this light's coords
                else:
                    old_coords = light_coords[l]
                    replace_coords = []
                    for oc in old_coords:
                        if oc in new_coords and tuple(oc) not in claimed_coords:
                            replace_coords.append(oc)
                    light_coords[l] = replace_coords
                    if len(replace_coords) == 1:
                        claimed_coords[tuple(replace_coords[0])] = True
            current_lights.extend(neighbor_lights)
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