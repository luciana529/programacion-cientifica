class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def mostrar_datos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")

    def es_mayor_de_edad(self):
        if self.edad >= 18:
            print("Es mayor de edad.")
        else:
            print("No es mayor de edad.")

persona1 = Persona("luciana", 34)
persona2 = Persona("Juan", 15)
persona1.mostrar_datos()
persona1.es_mayor_de_edad()

print("------------")

persona2.mostrar_datos()
persona2.es_mayor_de_edad()
