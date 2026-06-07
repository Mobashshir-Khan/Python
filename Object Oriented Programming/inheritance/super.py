class principal():
    def __init__(self):
        print("This is principal")
    a = 1

class teacher(principal):
    def __init__(self):
        print("This is teacher")
    def greet(self):
        print("Greeting from teacher")
        super().__init__()      # Goes to principal
    b = 2

class student(teacher):
    def __init__(self):
        super().__init__()      # Goes to teacher
        super().greet()         # Goes to teacher 
        print("This is student")
    c = 3

r = student()
print(r.a, r.b, r.c)

