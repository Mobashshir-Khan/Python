class student:
    name = "XYZ"
    age = 00
    batch = "AB"

    def getInfo(self):
        print(f"The student name is {self.name} and his age is {self.age} and his batch is {self.batch}")

    @staticmethod           #Used to describe that the method does not required any class attribute
    def greet():
        print("Good morning")

student1 = student()
student1.name = "Mobashshir"
student1.age = 19
student1.batch = "FE"
# print(student1.name, student1
# .age, student1.batch)

student1.getInfo()
student1.greet()