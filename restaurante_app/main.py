from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():
    # Importación de clases desde otros módulos
    # para reutilizar código organizado

    # CREACIÓN DE OBJETOS PRODUCTO
    producto1 = Producto("Arroz con pollo al horno", "plato", 4.50, True)
    producto2 = Producto("Guatita con arroz", "plato", 4.00, True)
    producto3 = Producto("Seco de gallina criolla", "plato", 5.50, False)
    producto4 = Producto("Sancocho de carne", "plato", 4.50, True)
    producto5 = Producto("Menestra de lenteja con arroz", "plato", 3.75, True)
    producto6 = Producto("Tortillas de maiz con queso", "plato", 2.50, True)
    producto7 = Producto("Jugo de guanabana", "bebida", 1.50, True)
    producto8 = Producto("Colada morada", "bebida", 1.25, True)
    producto9 = Producto("Agua de hierba luisa", "bebida", 1.00, True)
    producto10 = Producto("Jugo de tomate de arbol", "bebida", 1.50, True)

    # CREACIÓN DE OBJETOS CLIENTE
    cliente1 = Cliente("Verónica Suárez", 1, True)
    cliente2 = Cliente("Andrés Camacho", 2, True)
    cliente3 = Cliente("Lorena Quintero", 3, True)
    cliente4 = Cliente("Diego Narváez", 4, False)

    # ASIGNACIÓN DE PEDIDOS A LOS CLIENTES
    cliente1.agregar_pedido(producto1)
    cliente1.agregar_pedido(producto7)

    cliente2.agregar_pedido(producto3)
    cliente2.agregar_pedido(producto5)
    cliente2.agregar_pedido(producto9)

    cliente3.agregar_pedido(producto4)
    cliente3.agregar_pedido(producto10)

    cliente4.agregar_pedido(producto2)
    cliente4.agregar_pedido(producto6)
    cliente4.agregar_pedido(producto8)

    # Creación de un objeto Restaurante
    restaurante = Restaurante("La Receta Casera")

    # Registro de objetos en las listas del restaurante
    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)
    restaurante.agregar_producto(producto4)
    restaurante.agregar_producto(producto5)
    restaurante.agregar_producto(producto6)
    restaurante.agregar_producto(producto7)
    restaurante.agregar_producto(producto8)
    restaurante.agregar_producto(producto9)
    restaurante.agregar_producto(producto10)

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)
    restaurante.registrar_cliente(cliente3)
    restaurante.registrar_cliente(cliente4)

    # Visualización de la información almacenada en las listas
    print("=== RESTAURANTE ===")
    print(restaurante)

    print("\n=== MENÚ DISPONIBLE ===")
    restaurante.mostrar_menu()

    print("\n=== CLIENTES Y PEDIDOS ===")
    restaurante.mostrar_clientes()

# Punto de inicio del programa
if __name__ == "__main__":
    main()