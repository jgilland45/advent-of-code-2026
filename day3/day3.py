import sys
from collections import OrderedDict
from itertools import islice

# testing: /home/jason/dev/advent-of-code-2026/day3/ex1 1

def is_square_shape(tree_locations, tree1, tree2, is_perfect_square, squares_cache):
    # first, if only looking for perfect squares
    if (is_perfect_square):
        if (tree1[0] != tree2[0]):
            return False

    # vector from tree1 to tree2 [x,y]
    vector1 = tuple([tree2[1] - tree1[1], tree2[0] - tree1[0]])

    # if vector1 x is negative, that means we have left arm, and next is right arm
    if (vector1[0] <= 0):
        vector2 = tuple([vector1[1], -vector1[0]])
    # else we have right arm, and next is left arm
    else:
        vector2 = tuple([-vector1[1], vector1[0]])
    # get position of tree3
    tree3 = tuple([tree1[0] + vector2[1], tree1[1] + vector2[0]])
    if (tree3 not in tree_locations):
        return False

    # we have left arm
    if (vector2[0] <= 0):
        vector3 = tuple([vector2[1], -vector2[0]])
    # else we have right arm
    else:
        vector3 = tuple([-vector2[1], vector2[0]])
    # get position of tree4
    tree4 = tuple([tree3[0] + vector3[1], tree3[1] + vector3[0]])
    if (tree4 not in tree_locations):
        return False

    if (frozenset([tree1, tree2, tree3, tree4]) in squares_cache):
        return False

    squares_cache[frozenset([tree1, tree2, tree3, tree4])] = True
    return True

# TODO: make this faster if you want
def part1(file_name):
    tree_map = []
    num_squares = 0
    with open(file_name) as file:
        for line in file:
            tree_map.append(line)

    # find all the trees, and record their coords
    tree_locations = OrderedDict([])
    squares_cache = dict()
    for row in range(len(tree_map)):
        for col in range(len(tree_map[row])):
            if tree_map[row][col] == '#':
                tree_locations[tuple([row, col])] = tuple([row, col])

    # iterate through trees
    for tree1 in range(len(tree_locations) - 3):
        for tree2 in range(tree1 + 1, len(tree_locations) - 2):
            t1 = tree_locations[next(islice(tree_locations, tree1, None))]
            t2 = tree_locations[next(islice(tree_locations, tree2, None))]
            if is_square_shape(tree_locations, t1, t2, True, squares_cache):
                num_squares+=1

    print("Number of squares: " + str(num_squares))


# TODO: make this faster if you want
def part2(file_name):
    tree_map = []
    num_squares = 0
    with open(file_name) as file:
        for line in file:
            tree_map.append(line)

    # find all the trees, and record their coords
    tree_locations = OrderedDict([])
    squares_cache = dict()
    for row in range(len(tree_map)):
        for col in range(len(tree_map[row])):
            if tree_map[row][col] == '#':
                tree_locations[tuple([row, col])] = tuple([row, col])

    # iterate through trees
    for tree1 in range(len(tree_locations) - 3):
        for tree2 in range(tree1 + 1, len(tree_locations) - 2):
            t1 = tree_locations[next(islice(tree_locations, tree1, None))]
            t2 = tree_locations[next(islice(tree_locations, tree2, None))]
            if is_square_shape(tree_locations, t1, t2, False, squares_cache):
                num_squares+=1

    print("Number of squares: " + str(num_squares))


if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")