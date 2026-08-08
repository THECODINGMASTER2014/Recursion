print("=== Dream Recursion Labs ===")
print("Two rules of Recursion")
print(" 1. Call yoursel with a SMALLLER problem each time")
print(" 2. Have a base case to stop the recursion")
print()

def countup(n):
    if n > 10:
        return
    print(n, end=" ")
    countup(n + 1)
print("Counting 1 to 10 using recursion:")
countup(1)
print()
print()

def countdown(x):
    if x < 1:
        return
    print(x, end=" ")
    countdown(x - 1)
print("Counting 1 to 10 using recursion:")
countdown(10)
print()
print()

x = int(input("Enter a number to calculate factorial: "))
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
print("Factorial of", x, "is:", factorial(x))

import sys
print("Recursion limit is:", sys.getrecursionlimit(), "calls")
def no_base_case(n):
    print("Call", n, end ="")
    no_base_case(n + 1)

sys.setrecursionlimit(30)
try:
    no_base_case(1)
except RecursionError:
    print("\nRecursionError: Stack Overflow")

sys.setrecursionlimit(1000)
print("Rule : Always have a base case to stop the recursion")