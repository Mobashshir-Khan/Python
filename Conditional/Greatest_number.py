first = int(input("Enter the first number: "))
second = int(input("Enter the second number: "))
third = int(input("Enter the third number: "))
fourth = int(input("Enter the fourth number: "))

if first>second and first>third and first>fourth:
    print(first," is greatest")
elif second>first and second>third and second>fourth:
    print(second,"is greatest")
elif third>first and third>second and third>fourth:
    print(third,"is greatest")
else:
    print(fourth,"is greatest")