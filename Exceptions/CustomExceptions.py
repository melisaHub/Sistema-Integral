# Error cuando los datos del cliente son inválidos
class InvalidCustomerError(Exception):
    pass


# Error cuando un servicio no está disponible
class ServiceUnavailableError(Exception):
    pass


# Error relacionado con reservas
class ReservationError(Exception):
    pass