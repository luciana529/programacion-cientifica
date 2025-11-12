class Alumno:
    def __init__(self, nombre, nota):
        self.nombre = nombre
        self.nota = nota

    # Método para mostrar los datos del alumno
    def mostrar(self):
        print(f"Nombre: {self.nombre}")
        print(f"Nota: {self.nota}")

    # Método para verificar si aprobó o no
    def resultado(self):
        if self.nota >= 6:   # puedes cambiar el 6 según el criterio de aprobación
            print("Resultado: Aprobado ✅")
        else:
            print("Resultado: Desaprobado ❌")


# Programa principal
alumno1 = Alumno("Ana", 8)
alumno2 = Alumno("Luis", 4)

alumno1.mostrar()
alumno1.resultado()

print("------------")

alumno2.mostrar()
alumno2.resultado()
