# Part 1 correctly solved, though def a bit chaotic
# Haven't messed with nearest neighbor for the last year
# so this was my very rough solution (NO AI use)

def process_input(filename):
    with open(filename, 'r', encoding='utf8') as f:
        input = []
        for row in f:
            input.append(row.strip())

    return input

def find_squares(input):
    """
    Postion = Table[Row][Column]
    i: relative position to check
    Top Left: T[y][x]
    Top Right: T[y][x + i]
    Bot Left: T[y + i][x]
    Bot Right T[y + i][x + i]
    """
    # Knowing that all rows are the same length
    row_len = len(input[0])  # x-axis
    col_len = len(input)     # y-axis

    squares_count = 0
    for y, row in enumerate(input):
        for x, col_val in enumerate(row):
            # position must not be the last in the row
            if col_val == '#' and x != row_len - 1:
                # dist = row_len - x
                # x = 21, row_len = 25
                # dist = 4 --> [0, 1, 2, 3]
                dist = range(1, (row_len - x))
                for i in dist:
                    if (
                        # must not be the last row in the table
                        y + i <= col_len - 1
                        and row[x + i] == '#'
                        and input[y + i][x] == '#'
                        and input[y + i][x + i] == '#'
                    ):
                        squares_count += 1
            else:
                continue

    print(squares_count)
    return squares_count

def main():
    input = process_input('input.txt')
    find_squares(input)


if __name__ == '__main__':
    main()
