# polymorphism_challenge.py
# Activity 2: Polymorphism Challenge with move() method

# Base class
class Vehicle:
    def move(self):
        # Placeholder method (to be overridden)
        print("This vehicle moves in its own way.")

# Subclass for Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Subclass for Plane
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Subclass for Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Subclass for Bicycle
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚴")

# Testing polymorphism
if __name__ == "__main__":
    vehicles = [Car(), Plane(), Boat(), Bicycle()]
    
    # Each vehicle will perform 'move' differently
    for v in vehicles:
        v.move()
