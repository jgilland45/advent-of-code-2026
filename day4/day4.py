import sys

# testing: /home/jason/dev/advent-of-code-2026/day4/ex1 1

BARCODE_COLOURS = "roygbv"

# def replace_q(substr: str, char):
#     # find the first ? and replace with char
#     q_inx = substr.index('?')
#     if (q_inx == 0):
#         new_substr = char + substr[q_inx+1::]
#     elif (q_inx == len(substr) - 1):
#         new_substr = substr[0:q_inx] + char
#     else:
#         new_substr = substr[0:q_inx] + char + substr[q_inx+1::]
#     return new_substr

# def get_all_substr(substr):
#     all_subs = [substr]
#     final_list = []
#     while len(all_subs) > 0:
#         sub = all_subs.pop()
#         if "?" not in sub:
#             final_list.append(sub)
#             continue
#         # replace ?
#         for char in BARCODE_COLOURS:
#             new_sub = replace_q(sub, char)
#             all_subs.append(new_sub)

#     return final_list

def all_chars_same(chars):
    matching_char = "!"
    for char in chars:
        if char != "?":
            if matching_char == "!":
                matching_char = char
            else:
                if char != matching_char:
                    return False
    return True

def test_substr(substr_len, bc):
    substr = bc[0:substr_len]
    # go through each index of sub, and see if it matches with all 
    # necessary other substrs in the bc
    for i in range(substr_len):
        chars = []
        sub_i = substr[i]
        chars.append(sub_i)
        # match all other substrs
        for j in range(substr_len + i, len(bc), substr_len):
            cand_j = bc[j]
            chars.append(cand_j)
        if not all_chars_same(chars):
            return False
    return True

def part1(file_name):
    total_instructions = 0
    barcodes = []
    with open(file_name) as file:
        for line in file:
            barcodes.append(line.strip())

    for bc in barcodes:
        done = False
        for substr_len in range(1, len(bc) + 1):
            if (done):
                continue
            # test this substring
            if (test_substr(substr_len, bc)):
                total_instructions+=substr_len
                done = True
                break


    print('total instructions needed: ' + str(total_instructions))

def part2(file_name):
    total_instructions = 0
    barcodes = []
    with open(file_name) as file:
        for line in file:
            barcodes.append(line.strip())

    barcode = "".join(barcodes)
    done = False
    for substr_len in range(1, len(barcode) + 1):
        if (done):
            continue
        # test this substring
        if (test_substr(substr_len, barcode)):
            total_instructions+=substr_len
            done = True
            break


    print('total instructions needed: ' + str(total_instructions))


if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")