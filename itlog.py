class Vehicle:
    def __init__(self, brand, speed=0):
        self.brand = brand
        self.speed = speed

    def accelerate(self, amount):
        self.speed += amount


class Motorcycle(Vehicle):
    def __init__(self, brand, model, color, engine, speed=0):
        super().__init__(brand, speed)
        self.model = model
        self.color = color
        self.engine = engine

    def wheelie(self):
        print(self.brand, self.model, "pops a wheelie!")


m = Motorcycle("Yamaha", "YZF-R1", "Blue", "998cc")
m.accelerate(40)
m.wheelie()

print("Brand:", m.brand)
print("Model:", m.model)
print("Color:", m.color)
print("Engine:", m.engine)
print("Speed:", m.speed)
