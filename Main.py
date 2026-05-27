from Utils.LoggerConfig import logging

from Models.Customer import Customer
from Models.Reservation import Reservation

from Services.RoomService import RoomService
from Services.EquipmentRental import EquipmentRental
from Services.ConsultingService import ConsultingService


print("\n===== SOFTWARE FJ SYSTEM =====\n")

# Internal lists
customers = []
services = []
reservations = []


# OPERATION 1
print("OPERATION 1 - Valid Customer")

try:

    customer1 = Customer(
        1,
        "Melissa",
        "melissa@email.com"
    )

    customers.append(customer1)

    print(customer1.show_info())

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 2
print("\nOPERATION 2 - Valid Customer")

try:

    customer2 = Customer(
        2,
        "Juan",
        "juan@email.com"
    )

    customers.append(customer2)

    print(customer2.show_info())

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 3
print("\nOPERATION 3 - Invalid Customer ID")

try:

    customer3 = Customer(
        -1,
        "Carlos",
        "carlos@email.com"
    )

    customers.append(customer3)

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 4
print("\nOPERATION 4 - Invalid Customer Name")

try:

    customer4 = Customer(
        4,
        "",
        "test@email.com"
    )

    customers.append(customer4)

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 5
print("\nOPERATION 5 - Room Service Reservation")

try:

    room_service = RoomService(4)

    services.append(room_service)

    reservation1 = Reservation(
        customer1,
        room_service,
        4
    )

    reservation1.process()

    reservations.append(
        reservation1
    )

    print(
        f"Cost: {room_service.calculate_cost()}"
    )

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 6
print("\nOPERATION 6 - Equipment Rental")

try:

    equipment_service = EquipmentRental(3)

    services.append(
        equipment_service
    )

    reservation2 = Reservation(
        customer2,
        equipment_service,
        3
    )

    reservation2.process()

    reservations.append(
        reservation2
    )

    print(
        f"Cost: {equipment_service.calculate_cost()}"
    )

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 7
print("\nOPERATION 7 - Consulting Service")

try:

    consulting_service = ConsultingService(2)

    services.append(
        consulting_service
    )

    reservation3 = Reservation(
        customer1,
        consulting_service,
        2
    )

    reservation3.process()

    reservations.append(
        reservation3
    )

    print(
        f"Cost: {consulting_service.calculate_cost()}"
    )

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 8
print("\nOPERATION 8 - Invalid Room Service")

try:

    invalid_room = RoomService(-2)

    services.append(
        invalid_room
    )

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 9
print("\nOPERATION 9 - Invalid Equipment Rental")

try:

    invalid_equipment = EquipmentRental(0)

    services.append(
        invalid_equipment
    )

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


# OPERATION 10
print("\nOPERATION 10 - Invalid Reservation")

try:

    invalid_reservation = Reservation(
        customer1,
        room_service,
        -5
    )

    invalid_reservation.process()

except Exception as error:

    print(f"ERROR: {error}")

    logging.error(error)


print("\n===== SYSTEM SUMMARY =====")

print(
    f"Customers stored: "
    f"{len(customers)}"
)

print(
    f"Services stored: "
    f"{len(services)}"
)

print(
    f"Reservations stored: "
    f"{len(reservations)}"
)

print("\nSystem finished successfully.")
