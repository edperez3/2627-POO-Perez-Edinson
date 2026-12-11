"""Modelo de una mascota mediante programación orientada a objetos."""


class Mascota:
    """Representa una mascota con sus datos y acciones principales."""

    def __init__(self, nombre, especie, edad):
        if edad < 0:
            raise ValueError("La edad no puede ser negativa.")

        # Cada instancia conserva sus propios atributos.
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de esta mascota."""
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Muestra un sonido común para la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau!",
            "gato": "¡Miau!",
            "vaca": "¡Muuu!",
        }
        sonido = sonidos.get(self.especie.lower(), "Hace un sonido.")
        print(f"{self.nombre}: {sonido}")
