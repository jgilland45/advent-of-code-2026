import sys
# from sympy import symbols, Eq, factor, factor_list, Mul, solve
import math

# testing: /home/jason/dev/advent-of-code-2026/day8/ex1 2

def part1(file_name):
    i = 0
    seed = ""
    pass_start = -1
    pass_len = -1
    with open(file_name) as file:
        for line in file:
            match i:
                case 0:
                    seed = line.strip()[6::]
                case 1:
                    pass_start = int(line.strip()[15::])
                case 2:
                    pass_len = int(line.strip()[16::])
                case _:
                    continue
            i+=1

    step = 1
    prev_str = seed
    while len(prev_str) < (pass_start + pass_len):
        sub_start_idx = step - 1
        sub_str = prev_str[sub_start_idx:sub_start_idx + step]
        sub_str = "".join(reversed(sub_str))
        prev_str = prev_str + sub_str
        step+=1

    password = prev_str[pass_start-1:pass_start+pass_len-1]
    print(password)

def step_to_end_index(step, seed_len):
    return seed_len - 1 + ((step*(step+1)) / 2)

def index_to_step(index, seed_len):
    offset = int(index) - int(seed_len) + 1
    if offset <= 0:
        return 0  # Covers indices 0 through seed_len - 1
    # Ceiling of (-1 + sqrt(1 + 8 * offset)) / 2 (solved using quadratic forumula)
    return (math.isqrt(8 * offset - 1) + 1) // 2

def get_local_index_within_step(index, step, seed_len):
    starting_index_of_step = step_to_end_index(step, seed_len) + 1
    diff = index - starting_index_of_step
    return diff

def get_index_that_created_this_index(local_idx, step, seed_len):
    parent_idx = (step - 1) + ( (step - 1) - local_idx)
    if parent_idx < seed_len:
        return int(parent_idx)
    parent_step = index_to_step(parent_idx, seed_len)
    parent_local_idx = get_local_index_within_step(parent_idx, parent_step, seed_len)
    return get_index_that_created_this_index(parent_local_idx, parent_step, seed_len)


def part2(file_name):
    i = 0
    seed = ""
    pass_start = -1
    pass_len = -1
    with open(file_name) as file:
        for line in file:
            match i:
                case 0:
                    seed = line.strip()[6::]
                case 1:
                    # pass_start = int(line.strip()[15::]) + 100000000000000
                    pass_start = int(line.strip()[15::])
                case 2:
                    pass_len = int(line.strip()[16::])
                case _:
                    continue
            i+=1

    # for each index of the password, find the index that initially created it
    idxs = []
    for idx in range(pass_start, pass_start + pass_len + 1):
        step = index_to_step(idx, len(seed))
        local_idx = get_local_index_within_step(idx, step, len(seed))
        idxs.append(get_index_that_created_this_index(local_idx, step, len(seed)))

    print(idxs)
    result = "".join(seed[i] for i in idxs)
    print(result)


    # step = 1
    # prev_str = seed
    # while len(prev_str) < (pass_start + pass_len):
    #     sub_start_idx = step - 1
    #     sub_str = prev_str[sub_start_idx:sub_start_idx + step]
    #     sub_str = "".join(reversed(sub_str))
    #     prev_str = prev_str + sub_str
    #     step+=1

    # password = prev_str[pass_start-1:pass_start+pass_len-1]
    # print(password)



if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")