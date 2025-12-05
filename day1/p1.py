pos = 50


total_zeros = 0

file = input("give folder location: ")

with open(file, 'r') as file:
    content = file.read()
    lines = content.splitlines()

for line in lines:
    dir, num = line[0], int(line[1:])

    pos = (pos + ((1 if dir == "L" else -1) * num)) % 100
    if pos == 0:
        total_zeros += 1

print(total_zeros)
    