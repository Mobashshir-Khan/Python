age = int(input("Enter your age: "))

if age <= 0:
    print("You are entering",age,"which is not a valid age!!!")
elif age >= 18:
    print("You are eligible")
else:
    print("You are not eligible")