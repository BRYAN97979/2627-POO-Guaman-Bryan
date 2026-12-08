import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# Función para solicitar y registrar los datos de una mascota.
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ").strip()
    especie = input("Ingrese la especie de la mascota: ").strip()

    while True:
        edad_texto = input("Ingrese la edad de la mascota: ").strip()
        try:
            edad = int(edad_texto)
            if edad < 0:
                print("La edad no puede ser negativa.")
            else:
                break
        except ValueError:
            print("Ingrese una edad válida con números enteros.")

    return nombre, especie, edad


# Función para mostrar la información registrada de forma organizada.
def mostrar_informacion(nombre, especie, edad):
    print("\n--- Información de la mascota ---")
    print(f"Nombre: {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad: {edad} años")


# Programa tradicional: utiliza variables y funciones, sin clases ni objetos.
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)
