percent = float(input("Enter your percentage: "))

if percent>=90 and percent<=100:
    print("Your grade is \"Ex\"")
elif percent>=80 and percent<90:
    print("Your grade is \"A\"")
elif percent>=70 and percent<80:
    print("Your grade is \"B\"")
elif percent>=60 and percent<70:
    print("Your grade is \"C\"")
elif percent>=50 and percent<60:
    print("Your grade is \"D\"")
else:
    print("your grade is \"F\"")
    