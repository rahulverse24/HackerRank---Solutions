# Problem: Nested Lists
# Link: https://www.hackerrank.com/challenges/nested-list/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Nested Lists)
# Task: Given the names and grades of N students, store them in a nested list and print the name(s) of the student(s) with the second lowest grade, in alphabetical order, one name per line.
# Approach:
#   1. Read each student as [name, grade] into a nested list.
#   2. Use set() to get unique grades, sort them, and take index 1
#     (the second lowest grade).
#   3. Collect all names with that grade, sort alphabetically, and print.
# Time Complexity: O(1)
# Space Complexity: O(1)

if __name__ == '__main__':
    records = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        records.append([name, score])

    # Second lowest grade from the unique grades
    second_lowest = sorted(set(grade for student, grade in records))[1]

    # Names with that grade, sorted alphabetically
    names = sorted(student for student, grade in records if grade == second_lowest)

    # Print each name on a new line
    print(*names, sep='\n')
