class Person:
    def __init__(self, aname, dept):
        self.name = aname
        self.dept = dept
    
    def get_details(self):
        return f"Name: {self.name} Department:{self.dept}"

p1 = Person("Shubham", "CSE")
a = p1.get_details()
print(a)