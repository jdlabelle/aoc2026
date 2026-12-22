# Successful solutions for Day2 P1 and P2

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

def restructure_input(program):
    """Reorganize the input to solve Part 2"""
    optimal_cycle = 'rvbgyo'
    counts = dict()
    for char in program:
        if char not in counts:
            counts[char] = 1
        else:
            counts[char] += 1
    print(counts)
    restructured = ''
    for char in optimal_cycle:
        if char in counts:
            restructured += (counts.get(char) * char)
    
    return restructured

def main():
    program = process_input('input.txt')
    restructured = restructure_input(program)
    print(restructured)
    find_distance(restructured)


if __name__ == '__main__':
    main()
