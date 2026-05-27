import logging

from Exceptions.CustomExceptions import ReservationError


# Clase que representa una reserva
class Reservation:

    def __init__(
            self,
            customer,
            service,
            duration):

        self.customer = customer
        self.service = service
        self.duration = duration
        self.status = "Pending"

    # Confirmar reserva
    def confirm(self):

        self.status = "Confirmed"

        logging.info(
            f"Reservation confirmed for "
            f"{self.customer.name}"
        )

    # Cancelar reserva
    def cancel(self):

        self.status = "Cancelled"

        logging.info(
            f"Reservation cancelled for "
            f"{self.customer.name}"
        )

    # Procesar reserva
    def process(self):

        try:

            if self.duration <= 0:

                raise ReservationError(
                    "Invalid duration"
                )

            cost = (
                self.service
                .calculate_cost()
            )

        except Exception as error:

            logging.error(
                f"Reservation error: {error}"
            )

            raise ReservationError(
                "Error processing reservation"
            ) from error

        else:

            self.confirm()

            return cost

        finally:

            logging.info(
                "Reservation process finished"
            )