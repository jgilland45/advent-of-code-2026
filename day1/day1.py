import sys
from collections import Counter

def part1(file_name):
    nums = []
    with open(file_name) as file:
        for line in file:
            nums.append(int(line))
    counter: Counter = Counter(nums)
    most_common = counter.most_common(3)
    mult = 1
    for i in range(3):
        mult = mult * most_common[i][0]
    print(mult)

def part2(file_name):
    nums = []
    with open(file_name) as file:
        for line in file:
            nums.append(int(line))
    counter: Counter = Counter(nums)
    least_common = counter.most_common()[:-4:-1]
    mult = 1
    for i in range(3):
        mult = mult * least_common[i][0]
    print(mult)


if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")