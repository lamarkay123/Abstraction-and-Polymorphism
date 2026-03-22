class Shape:
    #method-calculate the area
    def area(self):
        pass
class Rectangle(Shape):
    #constructor assign values to a class
    def __init__(self, width, length):
        self.width = width
        self.length = length
    def area(self):
        return self.width * self.length
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    def area(self):
        return 0.5 * self.base * self.height
#ask the user for a shape
print("Choose a shape")
print("1. Rectangle")   
print("2. Circle")
print("3. Triangle")
choice=input("Enter choice 1, 2 or 3: ")
if choice=="1":
    length=float(input("Length: "))
    width=float(input("Width: "))
    shape = Rectangle(width, length)    
elif choice=="2":
    radius=float(input("Radius: "))
    shape = Circle(radius)
elif choice=="3":
    base=float(input("Base: "))
    height=float(input("Height: "))
    shape = Triangle(base, height)
else:
    print("Invalid choice")
    exit()
print("Area:", shape.area())