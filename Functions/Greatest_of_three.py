first = int(input("Enter first number: "))
second = int(input("Enter second number: "))
third = int(input("Enter third number: "))

def big(x, y, z):
    if x>y and x>z:
        return x
    elif y>x and y>z:
        return y
    else:
        return z
    
print("The greatest numver is:",big(first, second, third))
