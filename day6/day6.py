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

    # arbitrarily chose a corner to be [0,0]
    # the two neighbors are then built as [0,1] and [1,0]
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

                # dedupe new_coords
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

    max_coord_val = int(max_coord_val) - 1
    h = k = max_coord_val // 2

    # rotate 90 degrees until we match the intended
    one_x = light_coords['1'][0][0]
    one_y = light_coords['1'][0][1]
    two_x = light_coords['2'][0][0]
    two_y = light_coords['2'][0][1]
    three_x = light_coords['3'][0][0]
    three_y = light_coords['3'][0][1]

    for flip in range(2):
        for rotations in range(4):
            one = transform_coords(one_x, one_y, h, k, max_coord_val, flip, rotations)
            two = transform_coords(two_x, two_y, h, k, max_coord_val, flip, rotations)
            three = transform_coords(three_x, three_y, h, k, max_coord_val, flip, rotations)

            disp = check_orientation(one, two, three)
            if disp:
                a = light_coords['2026'][0][0]
                b = light_coords['2026'][0][1]
                answer = transform_coords(a, b, h, k, max_coord_val, flip, rotations)
                print(str(answer[0] + disp[0]) + "," + str(answer[1] + disp[1]))
                return

    print('ERRORR ROROROR EREROER')

# Apply the same flip and rotations to a pair of grid coordinates.
def transform_coords(x, y, h, k, max_coord_val, flip, rotations):
    x = int(x)
    y = int(y)

    if flip:
        x = max_coord_val - x

    for _ in range(rotations):
        x, y = h + (y-k), k - (x-h)

    return [x, y]

# Check the relative positions of lights 1, 2, and 3.
def check_orientation(one_coords, two_coords, three_coords):
    one_two_disp = [one_coords[0] - two_coords[0], one_coords[1] - two_coords[1]]
    one_three_disp = [one_coords[0] - three_coords[0], one_coords[1] - three_coords[1]]
    three_two_disp = [three_coords[0] - two_coords[0], three_coords[1] - two_coords[1]]

    real1 = [47,30]
    real2 = [29,59]
    real3 = [56,35]

    real12 = [real1[0] - real2[0], real1[1] - real2[1]]
    real13 = [real1[0] - real3[0], real1[1] - real3[1]]
    real32 = [real3[0] - real2[0], real3[1] - real2[1]]

    if real12 == one_two_disp and real13 == one_three_disp and real32 == three_two_disp:
        # return the translation needed
        disp_x = real1[0] - one_coords[0]
        disp_y = real1[1] - one_coords[1]
        return [disp_x, disp_y]

    return False

if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")