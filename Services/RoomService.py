from Models.Service import Service


# Servicio para reserva de salas
class RoomService(Service):

    def __init__(self, hours):

        super().__init__("Room Service")

        if hours <= 0:
            raise ValueError(
                "Hours must be greater than zero"
            )

        self.hours = hours

    # Calcular precio del servicio
    def calculate_cost(
            self,
            tax=0,
            discount=0):

        cost = self.hours * 50000

        cost += cost * tax

        cost -= cost * discount

        return cost

    # Descripción del servicio
    def description(self):

        return (
            f"Room reservation for "
            f"{self.hours} hours"
        )