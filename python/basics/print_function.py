# Problem: Print Function
# Link: https://www.hackerrank.com/challenges/python-print/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Input/Output)
# Task: Read an integer n and print all the numbers from 1 to n on a single line with no spaces between them.
# Approach: Generated the numbers with range(1, n + 1) and unpacked them into print() with sep='' so they join without any separator.
# Time Complexity: O(n)
# Space Complexity: O(1)

if __name__ == '__main__':
    n = int(input())
    
    for i in range(1, n + 1):
        print(i, end="")
