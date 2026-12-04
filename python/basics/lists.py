# Problem: Lists
# Link: https://www.hackerrank.com/challenges/python-lists/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Lists)
# Task: Start with an empty list, read N commands (insert, print, remove, append, sort, pop, reverse) and perform each one on the list in order.
# Approach: Read each command line, split it into words, and use if-elif checks on the command name to call the matching list method.
# Time Complexity: O(N * M), where M is the size of the list (insert, remove, pop and sort can take up to O(M) or O(M log M) per command)
# Space Complexity: O(M)

if __name__ == '__main__':
    n = int(input())
    lst = []

    actions = {
        "insert":  lambda i, e: lst.insert(i, e),
        "remove":  lambda e: lst.remove(e),
        "append":  lambda e: lst.append(e),
        "sort":    lambda: lst.sort(),
        "pop":     lambda: lst.pop(),
        "reverse": lambda: lst.reverse(),
        "print":   lambda: print(lst),
    }

    for _ in range(n):
        cmd, *args = input().split()
        actions[cmd](*map(int, args))
