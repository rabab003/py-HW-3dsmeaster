for i in range(1, 7):
    for j in range(1, 2*i + 1):
        print("*", end="")

    for j in range(1, 13 - 2*i):
        print(" ", end="")

    for j in range(1, 2*i + 1):
        print("*", end="")

    print()

for i in range(6, 0, -1):
    for j in range(1, 2*i + 1):
        print("*", end="")

    for j in range(1, 13 - 2*i):
        print(" ", end="")

    for j in range(1, 2*i + 1):
        print("*", end="")

    print()
