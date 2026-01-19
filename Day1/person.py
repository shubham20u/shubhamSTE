class Person:
    def _init_(self,name,dept):
        self.name=name
        self.dept =dept
    def get_Details(self):
        return f"Name:{self.name} DEPARTMENT:{self.dept}"
p1 =Person("Nitish","CS")
print(p1.name)
print(p1.dept)
print(p1.get_Details())

p2 =Person("Shubham","CSE")
print(p2.name)
print(p2.dept)
print(p2.get_Details())