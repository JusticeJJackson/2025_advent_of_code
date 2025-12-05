# file = "/Users/justice.jackson/src/2025_advent_of_code/day5/input.txt"
file = "/Users/justice.jackson/src/2025_advent_of_code/day5/test_input.txt"

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()

available_lines = False
count = 0
ranges = []
'''
[(3-5), (10-14)]
'''

def bin_search(start, end, ranges):

    if not ranges:
        ranges.append([start, end])

    left, right = 0, len(ranges) - 1

    mid = left + (right - left) / 2

    

    return ranges
for line in lines:
    if not line:
        available_lines = True
        continue


    # first half
    if not available_lines:
        start, end = int(line.split("-")[0]), int(line.split("-")[1])

        ranges= bin_search(start, end, ranges)
        

    # second half
    else:
        print(f"available")

print("count")
print(count)