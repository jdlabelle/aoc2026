# Day 1 part 1 & 2 SOLVED

def process_input(filename):
    nums = []
    with open(filename, 'r', encoding='utf8') as f:
        for line in f:
            nums.append(line.strip())
    return nums

def solve_commons(nums, bottom=False):
    counts = dict()
    # Could use the list count method, but that would be too easy
    for num in nums:
        if num not in counts:
            counts[num] = 1
        else:
            counts[num] += 1

    # three IDs that appear least often
    if bottom: 
        top_three = sorted(counts.items(), key=lambda x: x[1])[:3]
    # three IDs that appear most often
    else:
        top_three = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]

    # multiply all three numbers
    prod = 0
    for item in top_three:
        val, count = item
        cur = int(val)
        if not prod:
            prod = cur
        else:
            prod = cur * prod

    print(prod)
    return prod

def main():
    nums = process_input('input.txt')
    solve_commons(nums, bottom=True)

if __name__ == '__main__':
    main()
