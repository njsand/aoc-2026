# A solution to https://adventofcode.com/2026/day/1.

# Find the most and least common 3 numbers in a list of numbers.

# TODO:
# 
# I think we can use https://docs.python.org/3/library/heapq.html#heapq.nlargest at the end to pick
# out the largest (and smallest) three items instead of the current, ugly approach.
#
# Use default dict?

import sys
import heapq
from math import prod
from collections import defaultdict

counts = defaultdict(int)


for line in sys.stdin:
    counts[int(line)] += 1


# Find the the 3 most common numbers.
largest = [x[0] for x in heapq.nlargest(3, counts.items(), key=lambda x: x[1])]
print(prod(largest))

# Find the the 3 least common numbers.
smallest = [x[0] for x in heapq.nsmallest(3, counts.items(), key=lambda x: x[1])]
print(prod(smallest))

