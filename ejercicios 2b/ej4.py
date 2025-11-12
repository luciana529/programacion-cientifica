def calcular_porcentaje_pares(lista_numeros):
    if not lista_numeros:
        # Si la lista está vacía, el porcentaje de pares es 0
        return 0

    conteo_pares = 0
    for numero in lista_numeros:
        # Verificamos si el número es par
        # Un número es par si el residuo de su división por 2 es 0
        if numero % 2 == 0:
            conteo_pares += 1

    # Calculamos el porcentaje
    porcentaje = (conteo_pares / len(lista_numeros)) * 100

    # Redondeamos el porcentaje. Por defecto, Python's round() redondea al entero más cercano.
    # Si quieres redondear siempre hacia arriba o abajo, se necesitaría math.ceil o math.floor.
    # Para el propósito de "redondear el porcentaje calculado", round() es lo más común.
    porcentaje_redondeado = round(porcentaje)

    return porcentaje_redondeado

# --- Ejemplos de uso ---

# Ejemplo 1: Lista con números pares e impares
lista1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
porcentaje1 = calcular_porcentaje_pares(lista1)
print(f"Lista: {lista1}")
print(f"Porcentaje de números pares: {porcentaje1}%")
# Salida esperada: 50% (5 pares de 10 números)

print("-" * 30)

# Ejemplo 2: Lista solo con impares
lista2 = [1, 3, 5, 7, 9]
porcentaje2 = calcular_porcentaje_pares(lista2)
print(f"Lista: {lista2}")
print(f"Porcentaje de números pares: {porcentaje2}%")
# Salida esperada: 0%

print("-" * 30)

# Ejemplo 3: Lista solo con pares
lista3 = [2, 4, 6, 8, 10]
porcentaje3 = calcular_porcentaje_pares(lista3)
print(f"Lista: {lista3}")
print(f"Porcentaje de números pares: {porcentaje3}%")
# Salida esperada: 100%

print("-" * 30)

# Ejemplo 4: Lista vacía
lista4 = []
porcentaje4 = calcular_porcentaje_pares(lista4)
print(f"Lista: {lista4}")
print(f"Porcentaje de números pares: {porcentaje4}%")
# Salida esperada: 0%

print("-" * 30)

# Ejemplo 5: Lista con un porcentaje que requiere redondeo
lista5 = [1, 2, 3, 4, 5, 6, 7] # 3 pares (2,4,6) de 7 números -> 3/7 * 100 = 42.857...
porcentaje5 = calcular_porcentaje_pares(lista5)
print(f"Lista: {lista5}")
print(f"Porcentaje de números pares: {porcentaje5}%")
# Salida esperada: 43%
