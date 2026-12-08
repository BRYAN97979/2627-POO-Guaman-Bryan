import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


class Mascota:
    """Representa una mascota y sus datos básicos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los atributos de la mascota."""
        print("\n--- Información de la mascota ---")
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")

    def hacer_sonido(self):
        """Devuelve un sonido acorde a la especie de la mascota."""
        sonidos = {
            "perro": "¡Guau guau!",
            "gato": "¡Miau!",
            "loro": "¡Rrrra!",
            "conejo": "¡(sonido suave)!",
        }
        especie = self.especie.lower()
        return sonidos.get(especie, "Hace un sonido propio de su especie.")
