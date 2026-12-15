class Producto:
    """Representa un plato, bebida u otro producto del restaurante."""

    def __init__(self, nombre, categoria, precio):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def __str__(self):
        return f"{self.nombre} ({self.categoria}) - ${self.precio:.2f}"
