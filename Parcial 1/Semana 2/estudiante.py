# Tarea Semana 2: clases y objetos en Python
# Objeto del mundo real representado: un estudiante


class Estudiante:
    """Representa a un estudiante con sus datos básicos y algunas acciones."""

    def __init__(self, nombre, carrera, semestre, promedio):
        if semestre < 1:
            raise ValueError("El semestre debe ser mayor que cero.")
        if not 0 <= promedio <= 10:
            raise ValueError("El promedio debe estar entre 0 y 10.")

        self.nombre = nombre
        self.carrera = carrera
        self.semestre = semestre
        self.promedio = promedio

    def mostrar_informacion(self):
        """Muestra los datos del estudiante."""
        print(f"Estudiante: {self.nombre}")
        print(f"Carrera: {self.carrera}")
        print(f"Semestre: {self.semestre}")
        print(f"Promedio: {self.promedio}")

    def subir_semestre(self):
        """Pasa al estudiante al siguiente semestre."""
        self.semestre += 1
        print(f"{self.nombre} avanzó al semestre {self.semestre}.")

    def actualizar_promedio(self, nuevo_promedio):
        """Actualiza el promedio si está dentro de la escala de 0 a 10."""
        if not 0 <= nuevo_promedio <= 10:
            raise ValueError("El promedio debe estar entre 0 y 10.")
        self.promedio = nuevo_promedio
        print(f"El nuevo promedio de {self.nombre} es {self.promedio}.")


if __name__ == "__main__":
    estudiante1 = Estudiante("Ana Torres", "Tecnologías de la Información", 1, 8.5)
    estudiante2 = Estudiante("Luis Mora", "Ingeniería Civil", 3, 9.1)

    estudiante1.mostrar_informacion()
    estudiante1.actualizar_promedio(9.0)
    estudiante1.subir_semestre()
    print()

    estudiante2.mostrar_informacion()
    estudiante2.actualizar_promedio(9.4)
    estudiante2.subir_semestre()
