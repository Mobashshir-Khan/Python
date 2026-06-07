try:
    num = int(input("Enter the number: "))

    if num%2 == 0:
        print(f"The number {num} is even")
    
    else:
        count = 0
        for i in range(2, num):
            if num%i == 0:
                count += 1
                break

        if count == 0:
            print(f"The number {num} is prime")
        if num%2 != 0:
            print(f"The number {num} is odd")
            
except Exception as e:
    print(e)