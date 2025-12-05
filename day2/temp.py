import math
from collections import deque, defaultdict


file_str = '/Users/justice.jackson/src/2025_advent_of_code/day2/input.txt'
from functools import reduce, cache
from collections import deque
import json



with open(file_str, 'r') as file:
    content = file.read()
    lines = content.split(",")

invalid_numbers = defaultdict(list)

def get_digit_len(num):
    if num == 0: return 1
    return int(math.log10(num)) + 1

def get_numbers_for_non_overlapping_segments(num, window_size, total_digits):
    # Only run if the number can be perfectly divided into segments
    if total_digits % window_size != 0:
        return []

    ten_len = 10 ** window_size
    numbers = deque([])
    temp_num = num

    # This loop correctly extracts non-overlapping segments from right to left
    while temp_num > 0:
        numbers.appendleft(temp_num % ten_len)
        temp_num //= ten_len
        
    return list(numbers)

def is_invalid_corrected(num):
    digit_len = get_digit_len(num)

    # Check for window sizes W such that W is a proper divisor of digit_len (W < digit_len)
    for window in range(1, digit_len):
        if digit_len % window == 0:
            segments = get_numbers_for_non_overlapping_segments(num, window, digit_len)
            
            # If segments were extracted and all segments are numerically identical
            if segments and len(set(segments)) == 1:
                return True
                
    return False 

for line in lines:
    start, end = int(line.split("-")[0]), int(line.split("-")[1])

    for num in range(start, end + 1):
        # Skip numbers where segments will have leading zeros (like 8008 being 80 | 08) 
        # unless the segments are fully equal to zero (which only happens for 0000)
        # Since we are checking numbers >= 7779, this is a safe simplification.
        
        if is_invalid_corrected(num):
            invalid_numbers[f'{start}-{end}'].append(num)

def sum_dict(d: dict):
    total = 0

    for val in d.values():
        total += sum(val)
    return total

#print(json.dumps(invalid_numbers, indent=4))
#print(sum_dict(invalid_numbers))