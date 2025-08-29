class Vehicle:
    def move(self):
       #this method will be inherited in every sub class
        pass

# child class(car)
class Car(Vehicle):
    def move(self):
        print("Driving ")

# child class(plane)
class Plane(Vehicle):
    def move(self):
        print("Flying ")

# child class(boat)
class Boat(Vehicle):
    def move(self):
        print("Sailing ")

# child class(bycycle)
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling ")

# Create a list of the different vehicles
vehicles = [Car(), Plane(), Boat(), Bicycle()]


for vehicle in vehicles:
    vehicle.move()
