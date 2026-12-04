# Problem: Python: Division
# Link: https://www.hackerrank.com/challenges/python-division/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Operators)
# Task: Read two integers a and b, then print the integer division (a // b) on the first line and the float division (a / b) on the second line.
# Approach: Read both numbers with input() and convert them to int, then print a // b for integer division and a / b for float division.
# Time Complexity: O(1)
# Space Complexity: O(1)

if __name__ == '__main__':
    a = int(input())
    b = int(input())
    
    print(a//b)
    print(a/b)
