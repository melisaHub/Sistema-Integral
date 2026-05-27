from Models.Service import Service


class EquipmentRental(Service):

    def __init__(self, days):

        super().__init__("Equipment Rental")

        if days <= 0:
            raise ValueError(
                "Days must be greater than zero"
            )

        self.days = days

    def calculate_cost(self):

        return self.days * 30000

    def description(self):

        return (
            f"Equipment rental for "
            f"{self.days} days"
        )