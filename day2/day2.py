
def process_input(filename):
    with open(filename, 'r', encoding='utf8') as f:
        program = f.read().strip()
    return program

def find_distance(program):
    """Solve Day 2 Part 1"""
    cycle = 'roygbv'
    total_distance = 0
    cur_pos = 0    # 'r'
    for wp in program:
        new_pos = cycle.index(wp)
        if new_pos == cur_pos:
            total_distance += 6
        elif cur_pos >= new_pos:
            # b = 4, y = 2
            # dist = 4
            dist = (5 - cur_pos) + (new_pos + 1)
            total_distance += dist
            cur_pos = new_pos
        else: 
            total_distance += (new_pos - cur_pos)
            cur_pos = new_pos

    print(total_distance)
    return total_distance

def restructure_input(program) -> dict:
    counts = dict()
    for char in program:
        if char not in counts:
            counts[char] = 1
        else:
            counts[char] += 1
    print(counts)
    return counts

def find_distance_p2(counts: dict):
    """Solve Day 2 Part 2"""
    cycle = 'roygbv'
    total_distance = 0
    cur_pos = 0    # 'r'
    next_char = cycle[cur_pos - 1]
    # Need to figure out the accumulation, now that I know how to calculate the next char
    for char in counts:
        dist = counts[char] * 6



    # below this is dumb
    r_dist = counts['r'] * 6
    if 'v' in counts:
        total_distance += 5
    v_dist = counts['v'] * 6

    pass

def main():
    program = process_input('input.txt')
    restructure_input(program)
    #find_distance(program)


if __name__ == '__main__':
    main()
