# Modelo que representa un producto (plato o bebida) del restaurante.
class Producto:
    def __init__(self, codigo, nombre, categoria, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.stock = stock

    def hay_stock(self, cantidad=1):
        # Indica si hay unidades suficientes para vender.
        return cantidad > 0 and self.stock >= cantidad

    def descontar_stock(self, cantidad):
        # Reduce el inventario cuando se vende el producto.
        if self.hay_stock(cantidad):
            self.stock -= cantidad
            return True
        return False

    def __str__(self):
        return (
            f"[{self.codigo}] {self.nombre} ({self.categoria}) - "
            f"${self.precio:.2f} - Stock: {self.stock}"
        )
