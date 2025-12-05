import json
import math 
# file_str = '/Users/justice.jackson/src/2025_advent_of_code/day2/test2_input.txt'
file_str = '/Users/justice.jackson/src/2025_advent_of_code/day2/input.txt'
from functools import reduce, cache
from collections import deque, defaultdict



with open(file_str, 'r') as file:
    content = file.read()
    lines = content.split(",")

invalid_id = defaultdict(list)

def get_digit_len(num):
    if num == 0:
        return 1
    return int(math.log10(num))+1

@cache
def get_factors(num):
    return set(reduce(
        list.__add__,
        ([i, num//i] for i in range(1, int(num**0.5) + 1) if num % i == 0)))

def get_numbers_for_window_size(num, window_size):
    ten_len = 10 ** window_size
    numbers = deque([])

    while get_digit_len(num) > window_size:
        numbers.appendleft(num % ten_len)
        num //= ten_len

    numbers.appendleft(num)
    return numbers

def make_num_for_window_size(num, repeat):
    num_len = get_digit_len(num) * repeat

    new_num = 0
    tens_place = 10 ** 0

    while get_digit_len(new_num) < num_len:
        new_num += num * tens_place

        tens_place *= 10 ** get_digit_len(num)

    return new_num

def all_nums_are_nine(num):
    
    while num > 0:
        if num % 10 != 9:
            return False
        num //= 10

    return True

for line in lines:
    start, end = int(line.split("-")[0]), int(line.split("-")[1])
    # print(f"NEW LINE {line}")
    # print(f"{start=}, {end=}")
    
    seen = set()
    q = deque([start])
    while q:
        # input(f"{q}, {print(json.dumps(invalid_id, indent=2))}")
        # print(json.dumps(invalid_id, indent=4))
        curr = deque.popleft(q)

        if curr > end:
            continue
        curr_len = get_digit_len(curr)
        
        factors = get_factors(curr_len)

        for window_size in factors:
            # break if weve already counted this number

            # early exit if we have a window too large 
            if window_size == curr_len:
                continue


            numbers_by_windows = get_numbers_for_window_size(curr, window_size)
            # input(numbers_by_windows)
            # if all numbers are equal
            if len(set(numbers_by_windows)) == 1:
                if curr not in seen:
                    invalid_id[f'{start}-{end}'].append(curr)
                
                seen.add(curr)
                if all_nums_are_nine(curr):
                    if curr+1 not in seen:
                        q.appendleft(curr+1)
                else:
                    new_num = make_num_for_window_size(numbers_by_windows[0] + 1, curr_len / window_size)
                    if new_num not in seen:
                        q.appendleft(new_num)
                continue
            # numbers are not equal
            else:
                first_num = numbers_by_windows[0]

                # check to see if all numbers past first num are less than or equal to
                if all(num <= first_num for num in list(numbers_by_windows)[1:]):
                    new_num = make_num_for_window_size(first_num, curr_len / window_size)    
                else:
                    new_num = make_num_for_window_size(first_num + 1, curr_len / window_size)
                
                if new_num not in seen:
                    q.appendleft(new_num)
                
def sum_dict(d: dict):
    total = 0

    for val in d.values():
        total += sum(val)
    return total

print(json.dumps(invalid_id, indent=4))
print(sum_dict(invalid_id))

if file_str == '/Users/justice.jackson/src/2025_advent_of_code/day2/test2_input.txt':
    print(sum_dict(invalid_id) == 4174379265)
# correct answer for AOC
else:
    print(sum_dict(invalid_id) == 46666175279)

'''
            7779-10000
                window: 1
                    7779
                    8888: x
                    9999: x
                window: 2
                    7779
                    7878: x
                    7979: x
                    8080: x
                    8181: x
                    8282: x
                    8383: x
                

            '''






        
