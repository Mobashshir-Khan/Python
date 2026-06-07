# Inheritance is a way of creating a new class from an existing class

class employee:
    company = "ITC"
    def show(self):
        print(f"The name of employee is {self.name} and the salary is {self.salary}")

class programmer(employee):
    company = "Microsoft"
    def info(self):
        print(f"{self.name} is a programmer of {programmer.company}")

a = employee()
b = programmer()

print(a.company,b.company)
