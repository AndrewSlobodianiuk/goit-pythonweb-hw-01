from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self, make, model):
        pass

    @abstractmethod
    def create_motorcycle(self, make, model):
        pass


class Car(Vehicle):
    def __init__(self, name):
        self.name = name

    def start_engine(self):
        print(f"{self.name}: Engine started")


class Motorcycle(Vehicle):
    def __init__(self, name):
        self.name = name

    def start_engine(self):
        print(f"{self.name}: Engine started")


class USVehicleFactory(VehicleFactory):
    def create_car(self, make, model):
        return Car(f"{make} {model} (US Spec)")

    def create_motorcycle(self, make, model):
        return Motorcycle(f"{make} {model} (US Spec)")


class EUVehicleFactory(VehicleFactory):
    def create_car(self, make, model):
        return Car(f"{make} {model} (EU Spec)")

    def create_motorcycle(self, make, model):
        return Motorcycle(f"{make} {model} (EU Spec)")
