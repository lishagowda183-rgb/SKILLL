class Student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
s1=Student("lisha",21)
s2=Student("adarsh",20)
s1.display()

#two student obj with diff names,age,marks
class Student:
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
s1=Student("lisha",21 ,40)
s2=Student("adarsh",20,10)
print(s2.name)

#create a car class
class Car:
    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year
    def display(self):
        print("Brand:",self.brand)
        print("Model:",self.model)
        print("Year:",self.year)
c1=Car("BMW","X2",2001)
c2=Car("Indigo","s2",2010)
c1.display()
c2.display()

# Rectangle class
class Rectangle:
    def __init__(self,length,breadth):
        self.length=length
        self.breadth=breadth
    def area(self):
        return self.length * self.breadth
    def perimeter(self):
        return 2 * (self.length + self.breadth)
r1=Rectangle(10,5)
print(r1.area())
print(r1.perimeter())
    
