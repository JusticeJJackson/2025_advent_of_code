import json
import math 
from functools import reduce, cache
from collections import deque, defaultdict

file_str = '/Users/justice.jackson/src/2025_advent_of_code/day2/input.txt'

with open(file_str, 'r') as file:
    content = file.read()
    lines = content.split(",")

invalid_id = defaultdict(list)

def get_digit_len(num):
    if num == 0:
        return 1
    return int(math.log10(num))+1

@cache
def get_divisors(num):
    """Get all divisors of num (excluding num itself)"""
    divisors = []
    for i in range(1, int(num**0.5) + 1):
        if num % i == 0:
            divisors.append(i)
            if i != num // i and num // i != num:
                divisors.append(num // i)
    return sorted([d for d in divisors if d != num])

def extract_pattern(num, pattern_len):
    """Extract the first pattern_len digits from num"""
    num_len = get_digit_len(num)
    divisor = 10 ** (num_len - pattern_len)
    return num // divisor

def make_repeating_num(pattern, pattern_len, total_len):
    """Create a number by repeating pattern to fill total_len digits"""
    result = 0
    repeats = total_len // pattern_len
    
    for i in range(repeats):
        result = result * (10 ** pattern_len) + pattern
    
    return result

def is_repeating_pattern(num, pattern_len):
    """Check if num consists of pattern_len digits repeated"""
    num_len = get_digit_len(num)
    
    if num_len % pattern_len != 0:
        return False
    
    pattern = extract_pattern(num, pattern_len)
    expected = make_repeating_num(pattern, pattern_len, num_len)
    
    return num == expected

for line in lines:
    start, end = int(line.split("-")[0]), int(line.split("-")[1])
    
    seen = set()
    
    start_len = get_digit_len(start)
    end_len = get_digit_len(end)
    
    # For each possible total length in our range
    for total_len in range(start_len, end_len + 1):
        # For each valid pattern length (must repeat at least twice)
        divisors = get_divisors(total_len)
        
        for pattern_len in divisors:
            # Pattern must repeat at least twice
            if total_len // pattern_len < 2:
                continue
            
            # Start from smallest pattern with no leading zeros
            min_pattern = 10 ** (pattern_len - 1) if pattern_len > 1 else 1
            max_pattern = 10 ** pattern_len
            
            for pattern in range(min_pattern, max_pattern):
                repeated = make_repeating_num(pattern, pattern_len, total_len)
                
                if repeated > end:
                    break
                
                if repeated >= start and repeated not in seen:
                    seen.add(repeated)
                    invalid_id[f'{start}-{end}'].append(repeated)

def sum_dict(d: dict):
    total = 0
    for val in d.values():
        total += sum(val)
    return total

print(sum_dict(invalid_id))
print(sum_dict(invalid_id) == 46666175279)