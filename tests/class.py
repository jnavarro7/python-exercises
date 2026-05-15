class Car: 
    def __init__(self, color: str, make: str, model: str):
        self.color = color
        self.make = make
        self.model = model

class Driver:
    def __init__(self, country: str, name: str):
        self.country = country
        self.name = name

class Services:
    ... 

nissan: Car = Car('red', 'nissan', 'altima')
print(nissan.color)
print(nissan.make)
print(nissan.model) 

driver1: Driver = Driver('mexico', 'John')
print(driver1.country)
print(driver1.name)
