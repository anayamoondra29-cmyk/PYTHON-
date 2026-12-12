class Vehicle:
    def __init__(self, name, mileage, capacity):
        self.name = name
        self.mileage = mileage
        self.capacity = capacity


    def fare(self):
        return self.capacity * 100

class Bus(Vehicle):
    def fare(self):
        base_fare = super().fare()
        return base_fare * 1.10

bus = Bus("School Volvo", 12, 50)
print("Total Bus fare is:", bus.fare())

