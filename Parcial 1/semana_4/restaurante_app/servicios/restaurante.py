# Servicio que administra los productos y clientes del restaurante.
class Restaurante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def buscar_producto(self, codigo):
        # Devuelve el producto con ese código o None si no existe.
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def registrar_pedido(self, cliente, codigo, cantidad):
        # Valida el pedido y actualiza el stock y el consumo del cliente.
        producto = self.buscar_producto(codigo)
        if producto is None:
            print("Producto no encontrado.")
        elif cliente not in self.clientes:
            print("Cliente no registrado.")
        elif producto.descontar_stock(cantidad):
            total = producto.precio * cantidad
            cliente.registrar_consumo(total)
            print(
                f"Pedido: {cliente.nombre} pidió {cantidad} x "
                f"{producto.nombre} = ${total:.2f}"
            )
        else:
            print(f"Cantidad inválida o stock insuficiente de {producto.nombre}.")

    def mostrar_productos(self):
        print(f"\n--- Productos de {self.nombre} ---")
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print(f"\n--- Clientes de {self.nombre} ---")
        for cliente in self.clientes:
            print(cliente)
