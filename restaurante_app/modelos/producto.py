class Producto:
    def __init__(
        self,
        nombre: str,
        categoria: str,
        precio: float,
        disponible: bool
    ):
        # Identificadores descriptivos para almacenar
        # la información de cada producto
        self.nombre = nombre
        self.categoria = categoria
        # Tipo de dato numérico decimal
        self.precio = precio
        # Tipo de dato lógico
        self.disponible = disponible

    def mostrar_informacion(self) -> str:
        # Retorna una cadena de texto con la
        # información principal del producto
        return (
            f"{self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f}"
        )

    def __str__(self) -> str:
        # Representación en texto del objeto Producto
        return (
            f"{self.nombre} | "
            f"{self.categoria} | "
            f"${self.precio:.2f}"
        )