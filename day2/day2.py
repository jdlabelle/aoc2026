
def process_input(filename):
    with open(filename, 'r', encoding='utf8') as f:
        program = f.read().strip()
    return program

def find_distance(program):
    pass

def main():
    program = process_input('input.txt')
    print(program)


if __name__ == '__main__':
    main()

