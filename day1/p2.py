pos = 50


total_zeros = 0

file = "/Users/justice.jackson/src/2025_advent_of_code/day1/input.txt"

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()
'''
pos == 1

R99 -> raw_pos = 100 | pos == 0 | zero hits == 1

L1-> raw_pos = 0 | pos == 0 | zero hits == 1

l101 -> raw_pos = -100,

'''

def count_modulos(num):
    if num >= 0 and num < 100:
        return num, 0
    
    if num < 0:
        zeros = abs(num) // 100
        remainder = num % 100
        # Only add 1 if we actually wrapped (remainder != 0)
        if remainder != 0:
            zeros += 1
        return remainder, zeros
    else:
        return num % 100, (abs(num) // 100 )
        

for line in lines:
    dir, num = line[0], int(line[1:])

    new_pos, zeros = count_modulos(pos + ((1 if dir == "R" else -1) * num))
    # print(f"{line=}, {pos=}, {total_zeros=} {new_pos=}, {zeros=}")
    pos = new_pos
    total_zeros += zeros
    # if num > 100:
    #     text = input() 

print(total_zeros)