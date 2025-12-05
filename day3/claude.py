file = "/Users/justice.jackson/src/2025_advent_of_code/day3/input.txt"

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()

sum = 0
k = 12
iterations = 0
for line in lines:
    n = len(line)
    num = 0
    curr = 0  # current position in input string
    curr_k = 0  # number of output digits collected
    largest_seen = -1
    largest_pos = -1
    
    while curr_k < k:
        iterations += 1
        space_needed = n - (k - curr_k)
        
        if curr <= space_needed:
            # Still scanning for current output position
            curr_num = int(line[curr])
            if curr_num > largest_seen:
                largest_pos = curr
                largest_seen = curr_num
            curr += 1
        else:
            # Done scanning this range, commit the best digit
            num = (num * 10) + largest_seen
            curr = largest_pos + 1
            curr_k += 1
            # Reset for next output position
            largest_seen = -1
            largest_pos = -1
    
    sum += num

print(f'for {k=} {iterations=}')
print(sum)