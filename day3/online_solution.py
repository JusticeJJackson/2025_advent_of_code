def bin(string, lower, upper, c):
    middle = lower + (upper - lower) // 2
    if string[middle] < c:
        if middle == lower:
            return lower
        return bin(string, lower, middle, c)
    else:
        if middle == lower:
            return upper
        return bin(string, middle, upper, c)

def solve(string, k):
    buf = ['0'] * k
    upper = 1
    for i, s in enumerate(string):
        lower = k - min(k, len(string) - i)
        index = bin(buf, lower, upper, s)
        if index != k:
            upper = index + 1
            buf[index] = s
    return ''.join(buf)

with open('/Users/justice.jackson/src/2025_advent_of_code/day3/input.txt') as fh:
    inputs = fh.read().split()

# print(sum(int(solve(i, 2)) for i in inputs))
print(sum(int(solve(i, 12)) for i in inputs))
