# Assignment 2: Polymorphism Challenge

class Vehicle:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        print(f"A vehicle named {self.name} can move")

class Car(Vehicle):
    def move(self):
        print(f"The {self.name} car is driving on the road")

class Boat(Vehicle):
    def move(self):
        print(f"The {self.name} boat is sailing on water")

class Aircraft(Vehicle):
    def move(self):
        print(f"The {self.name} aircraft is flying in the air")

class Bicycle(Vehicle):
    def move(self):
        print(f"The {self.name} bicycle is pedaling on the street")

class Train(Vehicle):
    def move(self):
        print(f"The {self.name} train is moving on the railway")

class Motorcycle(Vehicle):
    def move(self):
        print(f"The {self.name} motorcycle is racing down the road")


# Polymorphism in action
vehicles = [
    Car("Toyota Camry"),
    Boat("Suzuki Marine"),
    Aircraft("Boeing 747"),
    Bicycle("BMX"),
    Train("Bullet Train"),
    Motorcycle("Bajaj Boxer")
]

for vehicle in vehicles:
    vehicle.move()