class Person:
    def __init__(self, ename, edept):
        self.name = ename
        self.dept = edept
    #self is keyword, use object of that class

    def get_details(self):
        return f"Name: {self.name} Department:{self.dept}"

p1 = Person("Shubham", "CSE")
a = p1.get_details()
print(a)