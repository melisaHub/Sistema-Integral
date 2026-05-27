from Models.Entity import Entity
from Exceptions.CustomExceptions import InvalidCustomerError


# Clase que representa un cliente
class Customer(Entity):

    def __init__(self, customer_id, name, email):

        if customer_id <= 0:
            raise InvalidCustomerError(
                "Customer ID must be greater than zero"
            )

        if not name.strip():
            raise InvalidCustomerError(
                "Customer name cannot be empty"
            )

        if "@" not in email:
            raise InvalidCustomerError(
                "Invalid email"
            )

        self.__customer_id = customer_id
        self.__name = name
        self.__email = email

    @property
    def name(self):
        return self.__name

    @property
    def email(self):
        return self.__email

    def show_info(self):

        return (
            f"ID: {self.__customer_id} | "
            f"Name: {self.__name} | "
            f"Email: {self.__email}"
        )