# Punto de arranque: crea objetos y demuestra el funcionamiento del sistema.
from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

restaurante = Restaurante("Sabores del Oriente")

# Registro de productos.
restaurante.agregar_producto(
    Producto("P01", "Seco de pollo", "Plato fuerte", 4.50, 10)
)
restaurante.agregar_producto(
    Producto("P02", "Encebollado", "Sopa", 3.75, 8)
)
restaurante.agregar_producto(
    Producto("P03", "Jugo de naranja", "Bebida", 1.25, 20)
)

# Registro de clientes.
cliente1 = Cliente("1600123456", "María Torres", "0991234567")
cliente2 = Cliente("1600654321", "Luis Andrade", "0987654321")
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Pedidos de ejemplo, incluido uno que no cuenta con stock suficiente.
restaurante.registrar_pedido(cliente1, "P01", 2)
restaurante.registrar_pedido(cliente2, "P03", 3)
restaurante.registrar_pedido(cliente2, "P02", 20)

# Muestra la información final organizada en consola.
restaurante.mostrar_productos()
restaurante.mostrar_clientes()
