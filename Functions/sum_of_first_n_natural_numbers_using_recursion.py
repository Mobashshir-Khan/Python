num = int(input("Enter the last number: "))

def sum(x):
    if x == 0:
        return 0
    return x + sum(x-1)

print("The sum of first",num,"natural numbers is:",sum(num))