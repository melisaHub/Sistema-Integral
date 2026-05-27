from abc import ABC, abstractmethod


# Clase abstracta para servicios
class Service(ABC):

    def __init__(self, name):

        self.name = name

    @abstractmethod
    def calculate_cost(self):
        pass

    @abstractmethod
    def description(self):
        pass