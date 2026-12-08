from mascota import Mascota

# Se crean al menos dos objetos de la clase Mascota.
mascota1 = Mascota("Max", "Perro", 4)
mascota2 = Mascota("Luna", "Gato", 2)

# Se ejecutan los métodos definidos para mostrar la información y el sonido.
print("PRIMERA MASCOTA")
mascota1.mostrar_informacion()
print(f"Sonido: {mascota1.hacer_sonido()}")

print("\nSEGUNDA MASCOTA")
mascota2.mostrar_informacion()
print(f"Sonido: {mascota2.hacer_sonido()}")
