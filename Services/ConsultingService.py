from Models.Service import Service


# Servicio de asesoría especializada
class ConsultingService(Service):

    def __init__(self, hours):

        super().__init__("Consulting Service")

        if hours <= 0:
            raise ValueError(
                "Hours must be greater than zero"
            )

        self.hours = hours

    # Calcular precio del servicio
    def calculate_cost(self):

        return self.hours * 80000

    # Descripción del servicio
    def description(self):

        return (
            f"Consulting service for "
            f"{self.hours} hours"
        )