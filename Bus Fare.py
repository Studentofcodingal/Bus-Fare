class Vehicle:
    def __init__(self, vehicle, fare):
        self.vehicle = vehicle
        self.fare = fare

    def display(self):
        print(f"Vehicle: {self.vehicle}")
        print(f"Fare: {self.fare}")


class Bus(Vehicle):
    def __init__(self, vehicle, fare):
        super().__init__(vehicle, fare)


a = Bus("Bus", 20)
a.display()