class Car:
    def move(self):
        print("Driving 🚗")

class Plane:
    def move(self):
        print("Flying ✈️")

class Boat:
    def move(self):
        print("Sailing 🚤")

class Bicycle:
    def move(self):
        print("Pedaling 🚴")

# Polymorphism in action
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    v.move()
