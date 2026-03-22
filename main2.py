from abc import ABC,abstractmethod
#create an abstract class
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass #blank method
#inheritance
class Car(Vehicle):
    def start(self):
        print("Car starts with a key")
class Bike(Vehicle):
    def start(self):
        print("Bike starts with a kick")
#object-execute the class methods
cr = Car()
bk = Bike()
#use the objects to execute the start methods
cr.start()
bk.start()