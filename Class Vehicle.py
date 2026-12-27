class Vehicle:
    def __init__(self, max_speed, milage):
        Vehicle.max_speed= max_speed
        Vehicle.milage= milage

modelX= Vehicle(240,  18)

print("The maximum speed of the model is:", modelX.max_speed)
print("The milage of the vehicle is:", modelX.milage)