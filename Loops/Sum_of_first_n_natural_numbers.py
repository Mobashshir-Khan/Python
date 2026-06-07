num = int(input("Enter the last number: "))

i = 1
sum = 0
while i <= num:
    sum += i
    i += 1

print("The sum of first",num,"natural numbers is:",sum)