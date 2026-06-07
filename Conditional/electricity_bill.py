try:
    unit = int(input("Enter the number of units: "))

    if unit > -1:
        if unit < 101:
            bill = unit * 5
        
        elif unit < 201:
           bill = (unit-100)*7 + 100*5

        else:
            bill = (unit-200)*10 + 100*7 + 100*5

    print(f"The billing amount is: {bill}")

except Exception as e:
    print(e)