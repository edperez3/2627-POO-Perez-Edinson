"""Punto de entrada para el programa de mascotas orientado a objetos."""

from mascota import Mascota


if __name__ == "__main__":
    # Se crean dos objetos diferentes a partir de la clase Mascota.
    mascota1 = Mascota("Luna", "Perro", 3)
    mascota2 = Mascota("Michi", "Gato", 2)

    for mascota in (mascota1, mascota2):
        print("\n--- Información de la mascota ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()
