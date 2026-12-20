import sys
import math

# testing: /home/jason/dev/advent-of-code-2026/day7/input1 2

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

def determine_instruction(instruction: list, cap: str):
    if instruction[0] == 'from':
        if cap == instruction[1]:
            return instruction
        else:
            first_word = instruction[2]
            word = instruction[1]
            coords = [str(-int(instruction[3][0])), str(-int(instruction[3][1]))]
            return ['from', first_word, word, coords]
    elif instruction[0] == 'between':
        if cap == instruction[1]:
            return instruction
        elif cap == instruction[2]:
            # if x was between y and z, this reads as:
            # "y is twice as far from z as x"
            return ['twice', cap, instruction[3], instruction[1]]
        else:
            return ['twice', cap, instruction[2], instruction[1]]
    else:
        return instruction

def get_other_verts(instruction: list, cap: str):
    if instruction[0] == 'between':
        if cap == instruction[1]:
            return [instruction[2], instruction[3]]
        elif cap == instruction[2]:
            return [instruction[1], instruction[3]]
        else:
            return [instruction[1], instruction[2]]
    elif instruction[0] == 'from':
        if cap == instruction[1]:
            return [instruction[2]]
        else:
            return [instruction[1]]
    else:
        return []

# TODO: need to check if in line AND not in the cache

def choose_next_instruction(instructions: list, cap: str, curr_line={}, cache=dict()):
    if curr_line == {}:
        curr_line[cap] = True
    instructions = iter(i for i in instructions if cap in i)
    while True:
        curr_instruction = next(instructions, None)
        if curr_instruction is None:
            print("BADBADBADBAD")
            return None, None, {}
        
        curr_vert = cap
        other_verts = get_other_verts(curr_instruction, cap)
        curr_instruction = determine_instruction(curr_instruction, cap)
        if all(vert not in curr_line or vert in cache for vert in other_verts):
            curr_line[curr_vert] = True
            return curr_instruction, curr_vert, curr_line
        # This candidate is already on the path; advance the outer iterator.

def recursively_find_cap_location(instructions: list, cap: str, curr_line = dict(), cache = dict()):
    curr_instruction, curr_vert, curr_line = choose_next_instruction(instructions, cap, curr_line, cache)
    if curr_vert in cache:
        return cache[curr_vert]
    if curr_instruction[0] == 'at':
        coords = [int(curr_instruction[2][0]), int(curr_instruction[2][1])]
        cache[curr_vert] = coords
        return coords
    elif curr_instruction[0] == 'from':
        from_loc = recursively_find_cap_location(instructions, curr_instruction[2], curr_line, cache)
        to_x = int(curr_instruction[3][0]) + from_loc[0]
        to_y = int(curr_instruction[3][1]) + from_loc[1]
        coords = [int(to_x), int(to_y)]
        cache[curr_vert] = coords
        return coords
    elif curr_instruction[0] == 'twice':
        other_loc = recursively_find_cap_location(instructions, curr_instruction[2], curr_line, cache)
        midpoint_loc = recursively_find_cap_location(instructions, curr_instruction[3], curr_line, cache)
        coords = [
            int(2 * midpoint_loc[0] - other_loc[0]),
            int(2 * midpoint_loc[1] - other_loc[1]),
        ]
        cache[curr_vert] = coords
        return coords
    else:
        # between
        loc_1 = recursively_find_cap_location(instructions, curr_instruction[2], curr_line, cache)
        loc_2 = recursively_find_cap_location(instructions, curr_instruction[3], curr_line, cache)
        mid_x = (loc_1[0] + loc_2[0]) / 2
        mid_y = (loc_1[1] + loc_2[1]) / 2
        coords = [int(mid_x), int(mid_y)]
        cache[curr_vert] = coords
        return coords

def instruction_to_equation(instruction: list, indexes: dict):
    """Convert one parsed instruction into coefficients and x/y values."""
    kind, name = instruction[0], instruction[1]
    if kind == 'at':
        return (
            {indexes[name]: 1.0},
            float(instruction[2][0]),
            float(instruction[2][1]),
        )
    elif kind == 'from':
        # name = source + offset, rearranged to name - source = offset.
        coefficients = {indexes[name]: 1.0}
        source_index = indexes[instruction[2]]
        coefficients[source_index] = coefficients.get(source_index, 0.0) - 1.0
        return coefficients, float(instruction[3][0]), float(instruction[3][1])
    else:  # between: name = (left + right) / 2
        coefficients = {indexes[name]: 1.0}
        for other_name in instruction[2:4]:
            other_index = indexes[other_name]
            coefficients[other_index] = coefficients.get(other_index, 0.0) - 0.5
        return coefficients, 0.0, 0.0

def solve_equations(names: list, rows: list, target: str):
    """Solve all location equations and return the target's coordinates."""
    indexes = {name: index for index, name in enumerate(names)}
    if target not in indexes:
        raise ValueError(f'No instruction refers to {target}')

    # Gaussian elimination removes location variables from the remaining
    # equations. X and Y use the same coefficients, so solve them together.
    pivot_columns = []
    pivot_row = 0
    for column in range(len(names)):
        candidates = [
            row for row in range(pivot_row, len(rows))
            if abs(rows[row][0].get(column, 0.0)) > 1e-12
        ]
        if not candidates:
            continue

        selected = min(candidates, key=lambda row: len(rows[row][0]))
        rows[pivot_row], rows[selected] = rows[selected], rows[pivot_row]
        coefficients, x_value, y_value = rows[pivot_row]
        divisor = coefficients[column]
        coefficients = {index: value / divisor for index, value in coefficients.items()}
        x_value /= divisor
        y_value /= divisor
        rows[pivot_row] = (coefficients, x_value, y_value)

        for row in range(pivot_row + 1, len(rows)):
            other, other_x, other_y = rows[row]
            factor = other.get(column, 0.0)
            if abs(factor) <= 1e-12:
                continue
            for index, value in coefficients.items():
                updated = other.get(index, 0.0) - factor * value
                if abs(updated) <= 1e-10:
                    other.pop(index, None)
                else:
                    other[index] = updated
            rows[row] = (other, other_x - factor * x_value, other_y - factor * y_value)

        pivot_columns.append(column)
        pivot_row += 1
        if pivot_row == len(rows):
            break

    # Extra instructions can make the system overdetermined. A leftover row
    # with no variables but a nonzero coordinate is a contradiction.
    for coefficients, x_value, y_value in rows[pivot_row:]:
        if not coefficients and (abs(x_value) > 1e-7 or abs(y_value) > 1e-7):
            raise ValueError('The location instructions are inconsistent')

    # Free variables represent locations the instructions do not anchor.
    # Track whether the requested location depends on any such variable.
    free_columns = set(range(len(names))) - set(pivot_columns)
    x_values = [0.0] * len(names)
    y_values = [0.0] * len(names)
    dependencies = [set() for _ in names]
    for column in free_columns:
        dependencies[column].add(column)

    for row in range(pivot_row - 1, -1, -1):
        coefficients, x_value, y_value = rows[row]
        column = pivot_columns[row]
        for other_column, value in coefficients.items():
            if other_column == column:
                continue
            x_value -= value * x_values[other_column]
            y_value -= value * y_values[other_column]
            if abs(value) > 1e-10:
                dependencies[column].update(dependencies[other_column])
        x_values[column] = x_value
        y_values[column] = y_value

    target_index = indexes[target]
    if dependencies[target_index]:
        raise ValueError(f'The instructions do not uniquely determine {target}')

    def clean_coordinate(value):
        nearest_integer = round(value)
        return nearest_integer if abs(value - nearest_integer) < 1e-7 else value

    return [clean_coordinate(x_values[target_index]), clean_coordinate(y_values[target_index])]


def solve_cap_location(instructions: list, target: str):
    # Keep every named location and every instruction. Multiple instructions
    # for the same location are additional constraints, not replacements.
    names = {instruction[1] for instruction in instructions}
    for instruction in instructions:
        if instruction[0] == 'from':
            names.add(instruction[2])
        elif instruction[0] == 'between':
            names.update(instruction[2:4])

    names = sorted(names)
    indexes = {name: index for index, name in enumerate(names)}
    rows = [instruction_to_equation(instruction, indexes) for instruction in instructions]
    return solve_equations(names, rows, target)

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

    print(solve_cap_location(instructions, 'X'))

if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")