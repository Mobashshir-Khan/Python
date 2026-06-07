row = int(input("Enter number of lines: "))

for i in range(1, row+1):
    for j in range(1, row+1):
        if j <= i:
            print("*",end="")

    print("\n")