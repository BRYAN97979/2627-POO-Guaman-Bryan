from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main():
    # Se crea el restaurante y se registran algunos productos y clientes.
    restaurante = Restaurante("Sabores de Casa")

    restaurante.agregar_producto(Producto("Seco de pollo", "Plato fuerte", 4.50))
    restaurante.agregar_producto(Producto("Jugo de naranjilla", "Bebida", 1.75))
    restaurante.agregar_producto(Producto("Cheesecake", "Postre", 2.80))

    restaurante.agregar_cliente(Cliente("Ana Lopez", "0991234567"))
    restaurante.agregar_cliente(Cliente("Carlos Perez", "0987654321"))

    # El servicio muestra la información registrada de forma organizada.
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
