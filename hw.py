def countdown(x):
    if x < 1:
        return
    print(x, end=" ")
    countdown(x - 1)
y = int(input("Enter a number to count down from: "))
print("Counting down from", y, "to 1 using recursion:")
countdown(y)
print()
print()