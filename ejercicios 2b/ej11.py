def encontrar_min_max(coleccion_numeros):
    """
    Encuentra el valor máximo y mínimo en una lista o tupla de números
    sin usar las funciones min() o max() nativas.

    Args:
        coleccion_numeros (list or tuple): Una lista o tupla de números.

    Returns:
        tuple: Una tupla (min_valor, max_valor) o (None, None) si la colección está vacía.
    """
    if not coleccion_numeros: # Verifica si la colección está vacía
        print("La colección está vacía, no se pueden determinar el mínimo y el máximo.")
        return None, None

    # Inicializamos min_valor y max_valor con el primer elemento de la colección.
    # Esto es seguro porque ya verificamos que la colección no está vacía.
    min_valor = coleccion_numeros[0]
    max_valor = coleccion_numeros[0]

    # Iteramos a través de la colección empezando desde el segundo elemento
    # ya que el primero ya fue usado para la inicialización.
    # Esto es más eficiente que empezar desde el principio si la colección es grande.
    for i in range(1, len(coleccion_numeros)):
        numero_actual = coleccion_numeros[i]

        if numero_actual < min_valor:
            min_valor = numero_actual

        if numero_actual > max_valor:
            max_valor = numero_actual

    # Una alternativa más simple (si se itera sobre todos los elementos, incluyendo el primero):
    # min_valor = float('inf')  # Inicializa con un valor "infinito" positivo
    # max_valor = float('-inf') # Inicializa con un valor "infinito" negativo
    # for numero in coleccion_numeros:
    #     if numero < min_valor:
    #         min_valor = numero
    #     if numero > max_valor:
    #         max_valor = numero
    # if min_valor == float('inf'): # Si la lista estaba vacía, se mantiene inf
    #     return None, None


    return min_valor, max_valor

# --- Ejemplos de uso ---

# Ejemplo 1: Lista de enteros
lista1 = [34, 12, 56, 8, 99, 23, 7]
min1, max1 = encontrar_min_max(lista1)
print(f"Lista: {lista1}")
print(f"Mínimo: {min1}, Máximo: {max1}")
# Salida esperada: Mínimo: 7, Máximo: 99

print("-" * 30)

# Ejemplo 2: Tupla de flotantes
tupla2 = (1.5, 3.2, 0.8, 4.1, 2.0)
min2, max2 = encontrar_min_max(tupla2)
print(f"Tupla: {tupla2}")
print(f"Mínimo: {min2}, Máximo: {max2}")
# Salida esperada: Mínimo: 0.8, Máximo: 4.1

print("-" * 30)

# Ejemplo 3: Colección con un solo elemento
lista3 = [42]
min3, max3 = encontrar_min_max(lista3)
print(f"Lista: {lista3}")
print(f"Mínimo: {min3}, Máximo: {max3}")
# Salida esperada: Mínimo: 42, Máximo: 42

print("-" * 30)

# Ejemplo 4: Colección vacía
tupla4 = ()
min4, max4 = encontrar_min_max(tupla4)
print(f"Tupla: {tupla4}")
print(f"Mínimo: {min4}, Máximo: {max4}")
# Salida esperada: (mensaje de vacío) Mínimo: None, Máximo: None

print("-" * 30)

# Ejemplo 5: Colección con números negativos
lista5 = [-5, -1, -10, -3]
min5, max5 = encontrar_min_max(lista5)
print(f"Lista: {lista5}")
print(f"Mínimo: {min5}, Máximo: {max5}")
# Salida esperada: Mínimo: -10, Máximo: -1

