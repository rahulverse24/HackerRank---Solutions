# Problem: Python If-Else
# Link: https://www.hackerrank.com/challenges/py-if-else/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Conditionals)
# Task: print "Weird" or "Not Weird" according to a number n
# Approach: Used if-elif-else with n % 2 to check odd/even, then range checks for even numbers.
# Time Complexity: O(1)
# Space Complexity: O(1)

import math
import os
import random
import re
import sys

n = int(input())

if n % 2 == 1:
    print("Weird")
elif n % 2 == 0 and 2 <= n <= 5:
    print("Not Weird")
elif n % 2 == 0 and 6 <= n <= 20:
    print("Weird")
else:
    print("Not Weird")
    
