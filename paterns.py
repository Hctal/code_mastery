n=int(input("Enter the number of rows: "))

def patternalpha(n):
    for i in range(1, n + 1):#spaces
        print(" " * (n - i), end="")
        for j in range(i):#toprintele
            print(chr(65 + j), end=" ")
        print()

patternalpha(n)

def patternnum(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(1, i + 1):
            print(j, end=" ")
        print()
patternnum(n)

def patternstar(n):
    for i in range(1, n + 1):
        print(" " * (n - i), end="")
        for j in range(i):
            print("*", end=" ")
        print()
patternstar(n)

n = 2   # number of rows

for i in range(1, n + 1):
    # Print leading spaces
    print(" " * (n - i), end="")

    # Print stars
    for j in range(1, 2*i):
        if j == 1 or j == 2*i - 1 or i == n:
            print("*", end="")
        else:
            print(" ", end="")
    print()
