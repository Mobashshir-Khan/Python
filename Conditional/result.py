first = float(input("Enter first subject marks: "))
second = float(input("Enter second subject mars: "))
third = float(input("Enter third subject marks: "))

total = (first+second+third)/3

if first>=33 and second>=33 and third>=33 and total>=40:
    print("You are passed!!!")
else:
    print("You are fail")
print("Total percentage:",total)