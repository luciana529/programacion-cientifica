# Ejercicio 6: Programa para mostrar asignaturas con mensaje "Yo estudio <asignatura>"

asignaturas_2 = ["Matemáticas", "Física", "Química", "Programación Científica", "Práctica profesional"]
print("Mensaje de estudio de las asignaturas:")
for asignatura in asignaturas_2:
    print(f"Yo estudio {asignatura}")

print("-" * 30)
# Ejercicio 7: Mostrar la materia favorita (basado en la lista anterior)

# Aquí se asume que la materia favorita es la primera de la lista.
# En un programa real, esto podría ser preguntado al usuario o determinado de otra manera.
materia_favorita = asignaturas_2[0]
print(f"Mi materia favorita es: {materia_favorita}")

print("-" * 30)