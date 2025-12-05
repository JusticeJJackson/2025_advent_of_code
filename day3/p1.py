file = "/Users/justice.jackson/src/2025_advent_of_code/day3/input.txt"
# file = "/Users/justice.jackson/src/2025_advent_of_code/day3/test_input.txt"

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()



'''
    L
3121910778619
    R
'''
sum = 0
for line in lines:
    # line is a str
    largest_num_so_far = 0
    left = 0

    for right in range(1, len(line)):
        num1, num2 = int(line[left]), int(line[right])

        largest_num_so_far = max(largest_num_so_far, (num1 * 10) + num2)

        if num2 > num1:
            left = right

    # print(f"{line=}\n{largest_num_so_far=}")
    sum += largest_num_so_far
    

print(f"{sum=}")