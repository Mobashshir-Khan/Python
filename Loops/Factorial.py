num = int(input("Enter the number: "))

fact = 1

if num == 0 or num == 1:
    fact = 1
else:
    for i in range(2,num+1):
        fact *= i

print("The fctorial of",num,"is:",fact)
