# Sistema de gestión de restaurante

**Estudiante:** Edinson Gonzalo Pérez Castillo

**Asignatura:** Programación Orientada a Objetos — Semana 4

## Descripción

Sistema básico en Python para registrar productos y clientes de un restaurante,
procesar pedidos validando el stock y mostrar la información en consola.

## Estructura del proyecto

```text
semana_4/
├── README.md
└── restaurante_app/
    ├── main.py
    ├── modelos/
    │   ├── producto.py
    │   └── cliente.py
    └── servicios/
        └── restaurante.py
```

Los modelos representan los productos y clientes. El servicio administra sus
registros y pedidos, mientras que `main.py` crea los objetos y demuestra el
funcionamiento del sistema.

## Ejecución

Desde la carpeta `semana_4/restaurante_app`, ejecuta:

```bash
python main.py
```

## Reflexión

Modularizar el software permite separar responsabilidades y mantener cada parte
del programa organizada. Esto facilita comprender, corregir y ampliar el código
sin tener que concentrar toda la lógica en un solo archivo.
