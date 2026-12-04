# Problem: Arithmetic Operators
# Link: https://www.hackerrank.com/challenges/python-arithmetic-operators/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Operators)
# Task: Read two integers a and b, then print their sum, difference (a - b) and product on three separate lines.
# Approach: Read both numbers with input() and convert them to int, then print the results using the +, - and * operators.
# Time Complexity: O(1)
# Space Complexity: O(1)

if __name__ == '__main__':
    a = int(input())
    b = int(input())
    
    print(a+b)
    print(a-b)
    print(a*b)
