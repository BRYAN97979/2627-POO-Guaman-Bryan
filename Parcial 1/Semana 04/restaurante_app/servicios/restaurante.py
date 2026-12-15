class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print(f"\nProductos de {self.nombre}:")
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        print(f"\nClientes de {self.nombre}:")
        for cliente in self.clientes:
            print(f"- {cliente}")
