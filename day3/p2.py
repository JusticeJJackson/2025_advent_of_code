file = "/Users/justice.jackson/src/2025_advent_of_code/day3/input.txt"
# file = "/Users/justice.jackson/src/2025_advent_of_code/day3/test_input.txt"

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()
    # print(len(content))

sum = 0
n = 12
for line in lines:
    line_len = len(line)
    # line is a str
    num = 0
    left = 0


    for i in range(n):
        largest_seen = -1
        largest_pos = -1
        ''''
        n = 3
        3459

        len(line) == 4

        '''
        space_needed = line_len - (n - i)

        curr = left

        for curr in range(left, space_needed+1):
        #    interations += 1
           curr_num = int(line[curr])

           if curr_num > largest_seen:
               largest_pos = curr
               largest_seen = curr_num

        num = (num * 10) + largest_seen
        left = largest_pos + 1
        # print(f"{num=}, {left=}, {space_needed=}")
    
    sum += num

print("ANSWER:")
print(sum)
'''
curr_max = 818
vvv
818181911112111999

'''

'''
digit == 100
k = 12

digits == 100
k == 99

O(100*12) == O(100*99)
'''