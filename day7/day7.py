import sys
import math

# testing: /home/jason/dev/advent-of-code-2026/day7/ex1 1

def parse_line(line: str):
    first_word, rest = line.split(' ', 1)
    _, rest = rest.strip().split('is', 1)
    if 'between' in rest:
        _, others = rest.strip().split('between')
        a, b = others.strip().split('and')
        return ['between', first_word, a.strip(), b.strip()]
    elif ('+' in rest or '-' in rest):
        coords, word = rest.strip().split('from')
        a, b = coords.strip().split(',')
        return ['from', first_word, word.strip(), [a.strip(), b.strip()]]
    else:
        _, coords = rest.strip().split('at')
        a, b = coords.strip().split(',')
        return ['at', first_word, [a.strip(), b.strip()]]

# TODO: break cycles in the search (X is () from Y, Y is () from X)
# need to have a dict of caps we are looking for, and don't use that
# cap as an input to finding another one in the same tree

# TODO: add a cache of locations
def recursively_find_cap_location(instructions: list, cap: str):
    curr_instruction = next((i for i in instructions if cap == i[1]), None)
    if curr_instruction is None:
        # the cap we are looking for is at the end of a 'from' instruction
        # so find it there
        curr_instruction = next((i for i in instructions if cap == i[2]), None)
    if curr_instruction[0] == 'at':
        return [int(curr_instruction[2][0]), int(curr_instruction[2][1])]
    elif curr_instruction[0] == 'from':
        from_loc = recursively_find_cap_location(instructions, curr_instruction[2])
        to_x = int(curr_instruction[3][0]) + from_loc[0]
        to_y = int(curr_instruction[3][1]) + from_loc[1]
        return [int(to_x), int(to_y)]
    else:
        # between
        loc_1 = recursively_find_cap_location(instructions, curr_instruction[2])
        loc_2 = recursively_find_cap_location(instructions, curr_instruction[3])
        mid_x = (loc_1[0] + loc_2[0]) / 2
        mid_y = (loc_1[1] + loc_2[1]) / 2
        return [int(mid_x), int(mid_y)]

def part1(file_name):
    instructions = []
    with open(file_name) as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            instructions.append(parse_line(line))

    print(recursively_find_cap_location(instructions, 'SHOVEL'))

def part2(file_name):
    instructions = []
    with open(file_name) as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            instructions.append(parse_line(line))

    print(recursively_find_cap_location(instructions, 'X'))

if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")