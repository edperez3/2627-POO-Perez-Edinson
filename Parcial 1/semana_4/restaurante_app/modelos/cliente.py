# Modelo que representa a un cliente del restaurante.
class Cliente:
    def __init__(self, cedula, nombre, telefono):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.consumo_total = 0.0

    def registrar_consumo(self, valor):
        # Suma el valor de un pedido al consumo total del cliente.
        self.consumo_total += valor

    def __str__(self):
        return (
            f"Cliente: {self.nombre} | C.I.: {self.cedula} | "
            f"Tel: {self.telefono} | Consumo: ${self.consumo_total:.2f}"
        )
