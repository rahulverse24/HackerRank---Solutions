# Problem: Lists
# Link: https://www.hackerrank.com/challenges/python-lists/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Lists)
# Task: Start with an empty list, read N commands (insert, print, remove, append, sort, pop, reverse) and perform each one on the list in order.
# Approach: Read each command line, split it into words, and use if-elif checks on the command name to call the matching list method.
# Time Complexity: O(N * M), where M is the size of the list (insert, remove, pop and sort can take up to O(M) or O(M log M) per command)
# Space Complexity: O(M)

if __name__ == '__main__':
    N = int(input())
    arr = []

    for _ in range(N):
        command = input().split()

        if command[0] == "insert":
            arr.insert(int(command[1]), int(command[2]))
        elif command[0] == "print":
            print(arr)
        elif command[0] == "remove":
            arr.remove(int(command[1]))
        elif command[0] == "append":
            arr.append(int(command[1]))
        elif command[0] == "sort":
            arr.sort()
        elif command[0] == "pop":
            arr.pop()
        elif command[0] == "reverse":
            arr.reverse()