import logging
import os

# Crear carpeta Logs si no existe
os.makedirs("Logs", exist_ok=True)

logging.basicConfig(
    filename="Logs/events.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)