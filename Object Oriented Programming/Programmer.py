class Programmer:
    company = "Microsoft"
    
    def __init__(self, name, salary, pin):
        self.name = name
        self.salary = salary
        self.pin = pin

first = Programmer("Mobashshir", 100000, 400095)
print(first.name, first.salary, first.pin)

second = Programmer("Bilal", 300000, 400095)
print(second.name, second.salary, second.pin)
