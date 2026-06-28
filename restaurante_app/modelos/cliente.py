class Cliente:
    def __init__(
        self,
        nombre: str,
        numero_mesa: int,
        activo: bool
    ):
        # Identificadores descriptivos para almacenar
        # la información de cada cliente
        self.nombre = nombre
        # Tipo de dato numérico entero
        self.numero_mesa = numero_mesa
        # Tipo de dato lógico
        self.activo = activo
        # Lista compuesta para almacenar los pedidos
        self.pedidos = []

    def agregar_pedido(self, producto) -> None:
        # Agrega un objeto Producto a la lista de pedidos
        self.pedidos.append(producto)

    def calcular_total(self) -> float:
        # Suma el precio de todos los productos pedidos
        total = 0.0
        for producto in self.pedidos:
            total += producto.precio
        return total

    def mostrar_informacion(self) -> str:
        # Retorna una cadena de texto con la
        # información principal del cliente
        return (
            f"{self.nombre} | "
            f"Mesa N°{self.numero_mesa}"
        )

    def __str__(self) -> str:
        # Representación en texto del objeto Cliente
        return (
            f"{self.nombre} "
            f"(Mesa N°{self.numero_mesa})"
        )