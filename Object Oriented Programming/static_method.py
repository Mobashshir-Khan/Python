class calculator:
    
    @staticmethod
    def greet():
        print("Hello!")
        
    def square(self, num):
        return num**2
    
    def cube(self, num):
        return num**3
    
    def root(self, num):
        return num**0.5
        
    

object = calculator()
object.greet()
num = int(input("Enter the number: "))

print("""
        1 - Square
        2 - Cube
        3 - Squareroot""")

opt = int(input("Enter the option of your choice: "))

if opt == 1:
    print("The square of",num,"is",object.square(num))
elif opt == 2:
    print("The cube of",num,"is",object.cube(num))
elif opt == 3:
    print("The squareroot of",num,"is",object.root(num) )