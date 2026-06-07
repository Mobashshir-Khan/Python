class principal():
    a = 1

class teacher(principal):
    b = 2

class student(teacher):
    c = 3

p = student()
print(p.a, p.b, p.c)