class Body:

    def __init__(self, mass, heat_capacity, temperature):
        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature
        if mass <= 0:
            print("Mass must be greater than 0")
        if heat_capacity <= 0:
            print("Heat capacity must be greater than 0")
        if temperature < 0:
            print("Temperature must be 0 or above")



    def add_heat(self, Q):
        delta_T = Q / (self.mass * self.heat_capacity)
        self.temperature += delta_T
        return self.temperature


if __name__ == "__main__":
    my_body = Body(100, 0.15, 200)
    print(my_body.add_heat(20))
    print(my_body.add_heat(-40))