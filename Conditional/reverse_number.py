num = int(input("Enter the number: "))

n = 0
while num > 0:
    m = num%10
    num //= 10
    n += m

print(n)