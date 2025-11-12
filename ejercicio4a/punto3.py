class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")
    def cumpleaños(self):
        self.edad += 1
        print(f"¡Feliz cumpleaños, {self.nombre}! Ahora tienes {self.edad} años.")


# Programa principal
persona1 = Persona("Luciana", 34)

# Mostrar datos iniciales
persona1.mostrar_datos()

# Cumpleaños
persona1.cumpleaños()

# Mostrar nuevamente
persona1.mostrar_datos()

