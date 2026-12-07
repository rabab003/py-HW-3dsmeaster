for i in range(1, 6):
    for j in range(1, 11):
        if j <= i or j > 10 - i:
            print("*", end="")
        else:
            print(" ", end="")
    print()

for i in range(4, 0, -1):
    for j in range(1, 11):
        if j <= i or j > 10 - i:
            print("*", end="")
        else:
            print(" ", end="")
    print()
