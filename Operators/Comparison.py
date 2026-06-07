first = int(input("Enter the first number: "))
second = int(input("Enter the second number: "))

if first > second:
    print(first,"is graeter")
elif second > first:
    print(second,"is greater")
else:
    print(first,"is equal to",second)