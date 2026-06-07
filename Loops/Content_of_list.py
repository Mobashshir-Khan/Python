list = []

value = int(input("Enter the number of values of list: "))

for i in range(1,value+1):
    list.append(input("Enter value: "))


print("The content of list is: ")
for i in range(0,value):
    print(list[i])