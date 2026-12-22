# Problem: List Comprehensions
# Link: https://www.hackerrank.com/challenges/list-comprehensions/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basic Data Types
# Task: Given integers x, y, z and n, print all coordinates [i, j, k]
#       where 0 <= i <= x, 0 <= j <= y, 0 <= k <= z and i + j + k != n,
#       in lexicographic increasing order.
# Approach: Use a list comprehension with three for clauses to generate
#           every combination of i, j and k, and keep only those whose
#           sum is not equal to n. The loop order (i, then j, then k)
#           produces the required lexicographic order.
# Time Complexity: O(1)
# Space Complexity: O(1)

if __name__ == '__main__':
    x = int(input())
    y = int(input())
    z = int(input())
    n = int(input())

    result = [[i, j, k]
              for i in range(x + 1)
              for j in range(y + 1)
              for k in range(z + 1)
              if i + j + k != n]

    print(result)
