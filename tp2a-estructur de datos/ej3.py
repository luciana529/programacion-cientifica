# Ejercicio 3: Evaluación de comparaciones de listas

print("Resultados de las comparaciones de listas:")
print(f"a. [1, 2, 3] < [1, 2]: {[1, 2, 3] < [1, 2]}")  # False (la primera lista es más larga)
print(f"b. [1, 1] < [1, 2]: {[1, 1] < [1, 2]}")    # True (el segundo elemento es menor)
print(f"c. [1, 3] < [1, 2]: {[1, 3] < [1, 2]}")    # False (el segundo elemento es mayor)
print(f"d. [10, 20, 30] > [1, 2, 3]: {[10, 20, 30] > [1, 2, 3]}")  # True (el primer elemento es mayor)
print(f"e. [10, 20, 3] > [1, 2, 3]: {[10, 20, 3] > [1, 2, 3]}")   # True (el primer elemento es mayor)
print(f"f. [10, 2, 3] > [1, 2, 3]: {[10, 2, 3] > [1, 2, 3]}")    # True (el primer elemento es mayor)
print(f"g. [1, 20, 30] > [1, 2, 3]: {[1, 20, 30] > [1, 2, 3]}")  # True (el segundo elemento es mayor)
print(f"h. [0, 2, 3] <= [1, 2, 3]: {[0, 2, 3] <= [1, 2, 3]}")  # True (el primer elemento es menor)
print(f"i. [1] < [2, 3]: {[1] < [2, 3]}")          # True (el primer elemento es menor)
print(f"j. [1] < [1, 2]: {[1] < [1, 2]}")          # True (la primera lista es más corta)
print(f"k. [1, 2] < [0]: {[1, 2] < [0]}")          # False (el primer elemento es mayor)

# Explicación de la comparación de listas en Python:
# Las listas se comparan elemento por elemento.
# La comparación se detiene tan pronto como se encuentra una diferencia.
# El resultado de la comparación se basa en la primera diferencia encontrada.
# Si una lista es un prefijo de otra lista más larga, la lista más corta se considera menor.

print("-" * 30)
