import sys
import math

# testing: /home/jason/dev/advent-of-code-2026/day6/ex2 2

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

def handle_multi_coord_lights(multi_coord_lights, light_coords, claimed_coords):
    for mcl in multi_coord_lights.keys():
        if not multi_coord_lights[mcl]:
            continue
        replace_coords = []
        for nc in light_coords[mcl]:
            if tuple(nc) not in claimed_coords:
                replace_coords.append(nc)
        light_coords[mcl] = replace_coords
        if len(replace_coords) == 1:
            claimed_coords[tuple(replace_coords[0])] = True
            multi_coord_lights[mcl] = False
            handle_multi_coord_lights(multi_coord_lights, light_coords, claimed_coords)
        else:
            multi_coord_lights[mcl] = True

def correct_orientation(x2, y2):
    one = [47, 30]
    two = [29, 59]
    three = [56, 35]
    # displacement between 1 and 2 are the same
    if ()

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

    max_coord_val = math.sqrt(len(light_dict.keys()))
    visited_lights = []
    current_lights = [four_corners[0]]
    light_coords = dict()
    claimed_coords = dict()
    multi_coord_lights = dict()

    # add bottom corner
    light_coords[four_corners[0]] = [[0,0]]
    claimed_coords[tuple([0,0])] = True

    # TODO: first, keep track of multi-coord lights,
    # then eliminate them when a coord is claimed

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
            visited_lights.append(light)
            light_coords[light_dict[light][0]] = [[0,1]]
            light_coords[light_dict[light][1]] = [[1,0]]
            claimed_coords[tuple([0,1])] = True
            claimed_coords[tuple([1,0])] = True
        else:
            # iterate through possibilities
            new_coords = []
            for c in coords:
                new_coord = [c[0] + 1, c[1]]
                if new_coord[0] < max_coord_val and new_coord[1] < max_coord_val:
                    new_coords.append(new_coord)
                
                new_coord = [c[0], c[1] + 1]
                if new_coord[0] < max_coord_val and new_coord[1] < max_coord_val:
                    new_coords.append(new_coord)

                #dedupe new_coords
                new_coords = list(map(list, dict.fromkeys(map(tuple, new_coords))))
            
            neighbor_lights = light_dict[light]
            for l in neighbor_lights:
                # we haven't gotten coords for this light
                if l not in light_coords:
                    replace_coords = []
                    for nc in new_coords:
                        if tuple(nc) not in claimed_coords:
                            replace_coords.append(nc)
                    light_coords[l] = replace_coords
                    if len(replace_coords) == 1:
                        claimed_coords[tuple(replace_coords[0])] = True
                        multi_coord_lights[l] = False
                        handle_multi_coord_lights(multi_coord_lights, light_coords, claimed_coords)
                    else:
                        multi_coord_lights[l] = True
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
                    # if trying to give coords to a neighbour "before" this one, skip it
                    if len(replace_coords) == 0:
                        light_coords[l] = old_coords
                    else:
                        light_coords[l] = replace_coords
                    if len(replace_coords) == 1:
                        claimed_coords[tuple(replace_coords[0])] = True
                        multi_coord_lights[l] = False
                        handle_multi_coord_lights(multi_coord_lights, light_coords, claimed_coords)
                    else:
                        multi_coord_lights[l] = True
            current_lights.extend(neighbor_lights)
            visited_lights.append(light)

    # now, we need to rotate coords as needed based on positions of 1,2,3
    # (x',y') = (h + (y - k), k - (x - h))
    # (x, y) = original coords
    # (h, k) = coords of fixed center

    # rotate 90 degrees until we match the intended
    x = light_coords['1'][0][0]
    y = light_coords['1'][0][1]
    h = max_coord_val // 2
    k = max_coord_val // 2
    for flip in range(2):
        for i in range(4):
            if flip and i == 0:
                x = max_coord_val - x
            x2 = h + (y-k)
            y2 = k - (x-h)
            # if rotated properly
            if x2 == 47 and y2 == 30:
                a = light_coords['2026'][0][0]
                b = light_coords['2026'][0][1]
                a2 = h + (b-k)
                b2 = k - (a-h)
                print(str(a2) + "," + str(b2))
                return
            # rotate it again
            else:
                x = x2
                y = y2
    print('ERRORR ROROROR EREROER')
if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")