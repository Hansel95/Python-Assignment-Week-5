# Base class
class Character:
    def __init__(self, name, origin):
        self.name = name
        self.origin = origin

    def introduce(self):
        print(f"I'm {self.name} from {self.origin}!")

# Subclass with added attributes and methods
class Superhero(Character):
    def __init__(self, name, origin, power, nemesis):
        super().__init__(name, origin)
        self.power = power
        self.nemesis = nemesis

    def use_power(self):
        print(f"{self.name} uses {self.power} to fight evil!")

    def fight(self):
        print(f"{self.name} battles {self.nemesis} in an epic showdown!")

# Example usage
hero1 = Superhero("SolarFlare", "Neo-Tokyo", "Solar Beam", "ShadowMist")
hero1.introduce()
hero1.use_power()
hero1.fight()


class Vehicle:
    def move(self):
        print("The vehicle moves forward.")

class Car(Vehicle):
    def move(self):
        print("Driving on the road ")

class Plane(Vehicle):
    def move(self):
        print("Flying through the sky")

class Boat(Vehicle):
    def move(self):
        print("Sailing across the water")

# Polymorphic behavior
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()

    