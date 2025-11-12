# Ejercicio 19: Intercambiar los valores de las tuplas
tuple1_intercambio = (11, 22)
tuple2_intercambio = (99, 88)

# Intercambio usando asignación múltiple
tuple1_intercambio, tuple2_intercambio = tuple2_intercambio, tuple1_intercambio

print(f"tuple1: {tuple1_intercambio}")
print(f"tuple2: {tuple2_intercambio}")

print("-" * 30)