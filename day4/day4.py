import sys

# testing: /home/jason/dev/advent-of-code-2026/day4/ex1 1

BARCODE_COLOURS = "roygbv"

def replace_q(substr: str, char):
    # find the first ? and replace with char
    q_inx = substr.index('?')
    new_substr = substr[0:q_inx] + [char] + substr[q_inx+1::]
    return new_substr

# TODO: make this smarter?
def get_all_substr(substr):
    all_subs = [substr]
    final_list = []
    while len(all_subs) > 0:
        sub = all_subs.pop()
        if "?" not in sub:
            final_list.append(sub)
            continue
        # replace ?
        for char in BARCODE_COLOURS:
            new_sub = replace_q(sub, char)
            all_subs.append(new_sub)

    return final_list

def test_substr(substr_len, bc):
    substr = bc[0:substr_len]
    # get all possible substr by replacing ?
    substrs = get_all_substr(substr)
    for sub in substrs:
        for i in range(substr_len, len(bc), substr_len):
            # match substring with next candidate
            candidates = get_all_substr(bc[i:i+substr_len])
            for cand in candidates:
                if (sub != cand):
                    # if we are at the end of the bc, only match the first n chars
                    if (len(cand) < substr_len):
                        substr_substr = sub[0:len(cand)]
                        if (substr_substr != cand):
                            return False
                    else:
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

# def part2(file_name):


if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    # elif (part == 2):
    #     part2(file_name)
    else:
        print("idk what to do man")