# A solution to https://adventofcode.com/2026/day/1.

# TLDR: Find the most common 3 numbers in a list of numbers.

# TODO:
# 
# I think we can use https://docs.python.org/3/library/heapq.html#heapq.nlargest at the end to pick
# out the largest (and smallest) three items instead of the current, ugly approach.
#
# Use default dict?

import sys


counts = dict()


def popit(d, f):
    """Find (and return) the (k,v) pair from dictionary d whose value v is chosen by the function f.
    The found pair is also deleted from d.

    Eg., popit(dict(a=5, b=6, c=4), max) returns (b,6) and removes it from the dict.

    Another example: popit(dict(x=5, y=4, z=999), min) returns (y, 4) and removes it.
    """
    found = f(d.items(), key=lambda x: x[1])
    del d[found[0]]

    return found


for line in sys.stdin:
    number = int(line)
    if counts.get(number):
        counts[number] += 1
    else:
        counts[number] = 1
    
# Part one
f = max
max1 = popit(counts, f)
max2 = popit(counts, f)
max3 = popit(counts, f)

print(max1[0] * max2[0] * max3[0])

# Part two
f = min
min1 = popit(counts, f)
min2 = popit(counts, f)
min3 = popit(counts, f)

print(min1[0] * min2[0] * min3[0])

