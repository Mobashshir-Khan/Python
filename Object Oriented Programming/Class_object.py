# A class is just like a blank form similar to bank forms, railway forms,etc. 
class Student:                  #This is a blueprint of object
    age = 00                    #This is class attribute
    batch = "AB"

# An object is the like a form which we have filled earlier it was a blank form i.e. class

# for student1
student1 = Student()
student1.name = "Mobashshir"    #This is an instance attribute which does not belong to class
student1.age = 19
student1.batch = "FE"
print(student1.name, student1.age, student1.batch)