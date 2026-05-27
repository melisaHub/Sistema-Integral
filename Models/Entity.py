from abc import ABC, abstractmethod

# Clase abstracta base del sistema
class Entity(ABC):

    @abstractmethod
    def show_info(self):
        pass