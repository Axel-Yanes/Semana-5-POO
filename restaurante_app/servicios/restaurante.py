from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self, nombre: str):
        # Identificador descriptivo para el nombre
        self.nombre = nombre
        # Estructuras de datos compuestas (listas)
        # para almacenar múltiples objetos
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto: Producto) -> None:
        # Agrega un objeto Producto a la lista del menú
        self.productos.append(producto)

    def registrar_cliente(self, cliente: Cliente) -> None:
        # Agrega un objeto Cliente a la lista
        self.clientes.append(cliente)

    def mostrar_menu(self) -> None:
        # Recorre la lista de productos y muestra
        # solo los que están disponibles
        for producto in self.productos:
            if producto.disponible:
                print(producto)

    def mostrar_clientes(self) -> None:
        # Recorre la lista de clientes y muestra
        # solo los que están activos con sus pedidos y total
        for cliente in self.clientes:
            if cliente.activo:
                print(cliente)
                for producto in cliente.pedidos:
                    print(f"  + {producto.mostrar_informacion()}")
                print(f"  Total a pagar: ${cliente.calcular_total():.2f}")

    def __str__(self) -> str:
        # Representación en texto del objeto Restaurante
        return self.nombre