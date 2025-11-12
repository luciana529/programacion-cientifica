class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def nombre_completo(self):
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")

class AlumnoInscripto(Persona):
    def __init__(self, nombre, apellido, edad, carrera):
        super().__init__(nombre, apellido)
        self.edad = edad
        self.carrera = carrera

    # Asegúrate de que esta línea esté correctamente indentada (4 espacios)
    def mostrar_datos_academicos(self):
        print(f"Nombre: {self.nombre}")
        print(f"Apellido: {self.apellido}")
        print(f"Carrera: {self.carrera}")

    # Asegúrate de que esta línea también lo esté (4 espacios)
    def validacion_edad(self):
        if self.edad >= 17:
            print("edad no valida para inscribirse")
        else:
            print("inscripto correctamente.")


def crear_alumno(nombre, apellido, edad, carrera):
    return AlumnoInscripto(nombre, apellido, edad, carrera)


alumno1 = crear_alumno("Luciana", "ramirez", 34, "programacion") 


print (alumno1.mostrar_datos_academicos())
alumno1.validacion_edad()
