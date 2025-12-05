import math 
file = '/Users/justice.jackson/src/2025_advent_of_code/day2/input.txt'

with open(file, 'r') as file:
    content = file.read()
    lines = content.split(",")

invalid_id_sum = 0

def get_digit_len(num):
    return int(math.log10(num))+1



for line in lines:
    start, end = int(line.split("-")[0]), int(line.split("-")[1])
    print(f"NEW LINE {line}")
    print(f"{start=}, {end=}")
    curr = start

    while curr <= end:
        curr_len = get_digit_len(curr)
        # input(f'curr len == {curr_len}')
        if curr_len % 2 != 0:
            print(f"    SKIP [{curr}]")
            curr = 10 ** (curr_len)
        # digit len is even therefore we can have repeated numbers
        else:
            half_len = (10 ** (curr_len // 2))
            first_half, second_half = curr // half_len, curr % half_len

            print(f"    {first_half=}, {second_half=}")
            if first_half == second_half:
                print(f"        HIT [{curr}]")
                invalid_id_sum += curr
                curr = ((first_half+1) * half_len) + ((first_half+1) % 10)
            # if the number isnt symetrical
            else:
                if first_half < second_half:
                    curr = ((first_half+1) * half_len) + ((first_half+1) % 10)
                else:
                    curr = ((first_half) * half_len) + (first_half)

            
        
            

        


print(invalid_id_sum)

# first, second = 12, 34

# print((first * 100 )+ second)