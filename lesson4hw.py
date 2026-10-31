class Transport:
    def __init__(self, speed):
        self.speed = speed

    def move(self):
        print("Транспорт їде")


class Car(Transport):
    def __init__(self, speed):
        super().__init__(speed)


class Bicycle(Transport):
    def __init__(self, speed):
        super().__init__(speed)


car = Car(100)
bike = Bicycle(20)

print("Машина:")
print("Швидкість:", car.speed)
car.move()

print("Велосипед:")
print("Швидкість:", bike.speed)
bike.move()