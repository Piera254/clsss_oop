# Base Class
class Vehicle:
    def move(self):
        pass   # abstract-like placeholder (we'll override in child classes)

# Derived Classes
class Car(Vehicle):
    def move(self):
        return "Driving "

class Plane(Vehicle):
    def move(self):
        return "Flying "

class Boat(Vehicle):
    def move(self):
        return "Sailing "

class Bicycle(Vehicle):
    def move(self):
        return "Pedaling "

# Demonstration
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    print(v.move())
