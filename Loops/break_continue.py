# Break exists the loop
# Continue skips the existing iteration

print("-----Break-----")
for i in range(100):
    if i==34:
        break
    print(i)

print("-----continue-----")
for i in range(100):
    if i==34:
        continue
    print(i)