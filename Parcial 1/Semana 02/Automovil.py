import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Programa de Autos
# Tema: Clases, atributos, métodos y objetos

class Automovil:
    def __init__(self, marca, modelo, color, velocidad=0):
        self.marca = marca
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad

    def mostrar_informacion(self):
        print("\n--- Información del automóvil ---")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Color: {self.color}")
        print(f"Velocidad actual: {self.velocidad} km/h")

    def acelerar(self, incremento):
        if incremento > 0:
            self.velocidad += incremento
            print(f"El {self.marca} {self.modelo} aceleró. Velocidad actual: {self.velocidad} km/h")
        else:
            print("El incremento debe ser mayor que cero.")

    def frenar(self, reduccion):
        if reduccion > 0:
            self.velocidad = max(0, self.velocidad - reduccion)
            print(f"El {self.marca} {self.modelo} frenó. Velocidad actual: {self.velocidad} km/h")
        else:
            print("La reducción debe ser mayor que cero.")


# Creación de dos objetos de la clase Automovil
automovil1 = Automovil("Toyota", "Corolla", "Blanco")
automovil2 = Automovil("Chevrolet", "Sail", "Rojo")

# Uso de los métodos del primer automóvil
print("PRIMER AUTOMÓVIL")
automovil1.mostrar_informacion()
automovil1.acelerar(40)
automovil1.frenar(15)

# Uso de los métodos del segundo automóvil
print("\nSEGUNDO AUTOMÓVIL")
automovil2.mostrar_informacion()
automovil2.acelerar(60)
automovil2.frenar(20)

# Mostrar el estado final de ambos objetos
print("\nESTADO FINAL DE LOS AUTOMÓVILES")
automovil1.mostrar_informacion()
automovil2.mostrar_informacion()
