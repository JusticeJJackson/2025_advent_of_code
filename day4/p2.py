file = "/Users/justice.jackson/src/2025_advent_of_code/day4/input.txt"
# file = "/Users/justice.jackson/src/2025_advent_of_code/day4/test_input.txt"

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()

grid = [[char for char in line] for line in lines]



def in_bounds(row, col):
    return 0 <= row < len(grid) and 0 <= col < len(grid[0])
 
dir = [
    (0, 1),
    (0, -1),
    (1, 1),
    (1, -1),
    (1, 0),
    (-1, 1),
    (-1, -1),
    (-1, 0),

]

sum = 0
queue = []
first = True
while queue or first:
    #exhaust the queue on each `round`
    while queue:
        row, col = queue.pop()
        grid[row][col] = "."

    first = False
    curr_round_count = 0
    for row in range(len(grid)):
        for col in range(len(grid[0])):
            count = 0
            if grid[row][col] == "@":
                for d in dir:
                    nr, nd = row + d[0], col + d[1]
                    if in_bounds(nr, nd):
                        if grid[nr][nd] == "@":
                            count += 1

                if count < 4:
                    queue.append((row,col))
                    sum += 1
                    curr_round_count += 1

print('ans:')
print(sum)



