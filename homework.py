#-- Homework --#

class BMW:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed
    
class Ferrari:
    def __init__(self, fuel_type, max_speed):
        self.fuel_type = fuel_type
        self.max_speed = max_speed

BMW1 = BMW("Petrol", 320)
Ferrari1 = Ferrari("Petrol", 360)

def car_detail(car):
    print(f"Fuel Type: {car.fuel_type}")
    print(f"Max Speed: {car.max_speed}")

print("BMW Details:")
car_detail(BMW1)

print("Ferrari Details:")
car_detail(Ferrari1)
