import random

n = random.randint(0, 100)
a = -1
guess = 0
while a != n:
    guess += 1
    a = int(input("Geuss the number: "))
    if a < n:
        print("Higher number please: ")
    elif a > n:
        print("Lower number please: ")
    else:
        print(f"You guees the correct number {n} in {guess} aattempts")

