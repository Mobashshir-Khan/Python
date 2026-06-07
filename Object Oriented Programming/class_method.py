class employee:
    a = 1
    @classmethod
    def show(cls):
        print(f"The vale of a is {cls.a}")

p = employee()
p.a = 45
p.show()