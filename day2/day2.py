import sys

pattern = "roygbv"
sort_pattern = "rvbgyo"

def part1(file_name):
    curr_idx = 0
    total_distance = 0
    with open(file_name) as file:
        instructions = file.read()
        for char in instructions:
            char_idx = pattern.find(char)
            if char_idx < 0:
                continue
            if (char_idx > curr_idx):
                total_distance = total_distance + (char_idx - curr_idx)
            else:
                total_distance = total_distance + (len(pattern) + char_idx - curr_idx)
            curr_idx = char_idx
    print('total distance: ' + str(total_distance))

def part2(file_name):
    order_map = {char: index for index, char in enumerate(sort_pattern)}
    curr_idx = 0
    total_distance = 0
    with open(file_name) as file:
        instructions = file.read()
        sorted_chars = sorted(instructions, key=lambda c: order_map.get(c, len(sort_pattern)))
        for char in sorted_chars:
            char_idx = pattern.find(char)
            if char_idx < 0:
                continue
            if (char_idx > curr_idx):
                total_distance = total_distance + (char_idx - curr_idx)
            else:
                total_distance = total_distance + (len(pattern) + char_idx - curr_idx)
            curr_idx = char_idx
    print('total distance: ' + str(total_distance))


if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")