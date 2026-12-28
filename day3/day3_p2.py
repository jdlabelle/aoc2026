# for p2 doing a cleaner nearest neighbor after reviewing the better work
# I did on a similar problem in AoC last year.

def process_input(filename):
    with open(filename, 'r', encoding='utf8') as f:
        grid = []
        for row in f:
            grid.append(row.strip())

    # a list of strings that represent grid rows
    # each row is an item in the list, each column is an index across rows
    return grid

def find_squares_p2(grid):
    """Same as p1 but now squares can be rotated"""
    square_count = 0
    x_len = len(grid[0])  # x-axis
    y_len = len(grid)     # y-axis
    
    for y in range(y_len):
        for x in range(x_len):
            if grid[y][x] == '#':
                res = search_squares(grid, y, x)
                if res:
                    square_count += 1

    print(square_count)
    return square_count

def search_squares(grid, row, col):
    """Find out if the current position is part of a square"""
    pass

def main():
    input = process_input('input.txt')
    find_squares_p2(input)


if __name__ == '__main__':
    main()
