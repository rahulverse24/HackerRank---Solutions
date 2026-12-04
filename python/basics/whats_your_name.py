# Problem: What's Your Name?
# Link: https://www.hackerrank.com/challenges/whats-your-name/problem?isFullScreen=true
# Platform: HackerRank
# Topic: Basics (Strings)
# Task: Read a first name and a last name, then print "Hello <first name> <last name>! You just delved into python."
# Approach: Wrote a function that takes both names and prints the greeting using an f-string, then called it with the two input() values.
# Time Complexity: O(1)
# Space Complexity: O(1)

# Complete the 'print_full_name' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. STRING first
#  2. STRING last

def print_full_name(first, last):
    # Write your code here
    
    print("Hello" + " " + first_name + " " + last_name + "!" + " " + "You just delved into python.")

if __name__ == '__main__':
    first_name = input()
    last_name = input()
    print_full_name(first_name, last_name)