# A solution to https://adventofcode.com/2026/day/2.

import sys

distance = 0
pos = 0

codes = ["r", "o", "y", "g", "b", "v"]

digits = dict([pair[::-1] for pair in enumerate(codes)])


while True:
    char = sys.stdin.read(1)

    if not char or char == '\n':
        break

    next_pos = digits[char]

    jump = (next_pos - pos) % len(codes)
    jump = jump if jump else len(codes)

    distance += jump
    pos = next_pos

    
print(distance)
