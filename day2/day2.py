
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

def find_distance_p2(program):
    """Solve Day 2 Part 2"""
    pass

def main():
    program = process_input('input.txt')
    find_distance(program)


if __name__ == '__main__':
    main()
