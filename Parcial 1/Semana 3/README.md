# Semana 3: Programación tradicional y POO

**Estudiante:** Edinson Gonzalo Pérez Castillo

## Descripción

Este proyecto resuelve el registro y la presentación de información básica de
mascotas (nombre, especie y edad) con dos enfoques:

- **Programación tradicional** (`programacion_tradicional/tradicional.py`):
  solicita los datos por teclado y utiliza variables y funciones para
  registrarlos y mostrarlos. No define clases.
- **Programación Orientada a Objetos**
  (`programacion_poo/mascota.py` y `programacion_poo/main.py`): define la clase
  `Mascota`, sus atributos y métodos, y crea dos objetos para mostrar sus datos
  y sonidos.

## Ejecución

Desde esta carpeta, ejecute cada programa con Python:

```bash
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

En Windows también puede usar `py` en lugar de `python`.

## Reflexión

En la programación tradicional, los datos se manejan mediante variables y se
pasan a funciones que realizan tareas específicas. Es un enfoque directo y
fácil de seguir para un problema pequeño, aunque al agregar más mascotas hay
que administrar y pasar cada dato por separado.

En POO, la clase `Mascota` agrupa los datos relacionados (atributos) y las
acciones que puede realizar (métodos). Cada objeto mantiene su propia
información, lo que facilita representar varias mascotas y organizar el código
cuando el programa crece. Para este ejemplo pequeño ambos enfoques funcionan;
la POO ofrece una estructura más fácil de ampliar con nuevas mascotas o
comportamientos.
