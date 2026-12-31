# A solution to https://adventofcode.com/2026/day/2.

import sys

CODES = ["r", "o", "y", "g", "b", "v"]
DIGITS = dict([pair[::-1] for pair in enumerate(CODES)])

distance = 0
pos = 0


while True:
    char = sys.stdin.read(1)

    if not char or char == '\n':
        break

    next_pos = DIGITS[char]

    jump = (next_pos - pos) % len(CODES)
    jump = jump if jump else len(CODES)

    distance += jump
    pos = next_pos

    
print(distance)
