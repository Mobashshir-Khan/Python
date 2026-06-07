# One class is derived from multiplt claas is called multiple inheritance

class employee:
    company = "ITC"
    name = "mobashshir"
    salary = 646466
    def show(self):
        print(f"The name of employee is {self.name} and the salary is {self.salary}")

class coder:
    language = "Python"
    def languag(self):
        print(f"The language is {self.language}")

class programmer(employee,coder):
    company = "Microsoft"
    def info(self):
        print(f"{self.name} is a programmer of {programmer.company}")

a = employee()
b = programmer()

b.show()
b.languag()