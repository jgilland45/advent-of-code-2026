import sys
import math

# testing: /home/jason/dev/advent-of-code-2026/day5/ex1 1

class Controls:
    def __init__(self):
        self.appends = dict()
        self.mults = dict()
        self.divs = dict()
        self.repls = dict()
        self.oct = False
        self.bksp = False

    def go_through_all_presses(self, disp: str):
        presses = []
        # appends
        for app in self.appends.keys():
            if disp == '0':
                presses.append(app)
            else:
                presses.append(disp + app)
        # mults
        for mult in self.mults.keys():
            product = int(mult) * int(disp)
            presses.append(str(product))
        # divs
        for div in self.divs.keys():
            quot = math.floor(int(disp) / int(div))
            presses.append(str(quot))
        # repls
        for repl in self.repls.keys():
            new_disp = disp.replace(repl[0], repl[1])
            presses.append(new_disp)
        # oct
        if self.oct:
            presses.append(str(oct(int(disp))[2:]))
        # bksp
        if self.bksp:
            new_disp = disp[:-1]
            if len(new_disp) == 0:
                presses.append('0')
            else:
                presses.append(disp[:-1])
        return presses

    def num_buttons(self):
        count = 0
        for app in self.appends.keys():
            count+=1
        # mults
        for mult in self.mults.keys():
            count+=1
        # divs
        for div in self.divs.keys():
            count+=1
        # repls
        for repl in self.repls.keys():
            count+=1
        # oct
        if self.oct:
            count+=1
        # bksp
        if self.bksp:
            count+=1

        return count


def get_controls(input_text: str):
    control_strs = input_text.split(" ")
    controls = Controls()
    for s in control_strs:
        first_ch = s[1]
        match first_ch:
            case "*":
                controls.mults[s[2]] = s[2]
            case "/":
                controls.divs[s[2]] = s[2]
            case "o":
                controls.oct = True
            case "b":
                controls.bksp = True
            case _:
                if s[2] == "-":
                    controls.repls[tuple([s[1], s[4]])] = tuple([s[1], s[4]])
                else:
                    controls.appends[s[1]] = s[1]
    return controls

def part1(file_name):
    with open(file_name) as file:
        controls = get_controls(file.readline())

    all_potential_disps = []
    explored_disps = []
    recent_disps = [["0", 0]]

    # go through 3 presses
    while len(recent_disps) > 0:
        old_disp, num_pressed = recent_disps.pop(0)
        if num_pressed == 3:
            continue
        # TODO: make faster using dict?
        if old_disp in explored_disps:
            continue
        recent_disps.extend(list(map(lambda x: [x, num_pressed + 1], controls.go_through_all_presses(old_disp))))
        all_potential_disps.extend(list(map(lambda x: x[0], recent_disps)))
        explored_disps.append(old_disp)

    deduped = list(dict.fromkeys(all_potential_disps))
    total_sum = 0
    for num_str in deduped:
        total_sum+=int(num_str)

    print(total_sum)


def part2(file_name):
    with open(file_name) as file:
        controls = get_controls(file.readline())

    all_potential_disps = []
    explored_disps = []
    recent_disps = ["0"]

    while len(recent_disps) > 0:
        old_disp = recent_disps.pop(0)
        if len(old_disp) > 4:
            all_potential_disps.remove(old_disp)
            continue
        if old_disp in explored_disps:
            continue
        presses = controls.go_through_all_presses(old_disp)
        for press in presses:
            if len(press) > 4 or press in explored_disps:
                continue
            recent_disps.append(press)
        all_potential_disps.extend(recent_disps)
        explored_disps.append(old_disp)

    deduped = list(dict.fromkeys(all_potential_disps))
    total_sum = 0
    for num_str in deduped:
        total_sum+=int(num_str)

    print(total_sum)

if __name__ == "__main__":
    file_name = sys.argv[1]
    part = int(sys.argv[2])
    if (part == 1):
        part1(file_name)
    elif (part == 2):
        part2(file_name)
    else:
        print("idk what to do man")