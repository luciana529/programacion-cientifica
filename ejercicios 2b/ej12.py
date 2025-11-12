def contar_impares_mayores_que_10(lista_numeros):

    conteo = 0
    numeros_encontrados = [] # Opcional: para listar los números que cumplen la condición

    for numero in lista_numeros:
        # Condición 1: El número es impar (resto de la división por 2 NO es 0)
        # Condición 2: El número es mayor que 10
        if numero % 2 != 0 and numero > 10:
            conteo += 1
            numeros_encontrados.append(numero) # Agrega el número a la lista

    print(f"\nLa lista de números es: {lista_numeros}")
    print(f"Cantidad de números impares y mayores que 10: {conteo}")

    if conteo > 0:
        print(f"Estos números son: {numeros_encontrados}")
    else:
        print("No se encontraron números que cumplan la condición.")

    return conteo

# --- Ejemplos de uso ---

# Ejemplo 1: Con varios números que cumplen la condición
lista1 = [1, 5, 9, 11, 13, 15, 18, 21, 22, 25, 30]
contar_impares_mayores_que_10(lista1)
# Salida esperada: Cantidad: 5. Estos números son: [11, 13, 15, 21, 25]

print("-" * 50)

# Ejemplo 2: Sin números que cumplan la condición (solo menores o pares)
lista2 = [2, 4, 6, 8, 10, 12, 14, 16]
contar_impares_mayores_que_10(lista2)
# Salida esperada: Cantidad: 0. No se encontraron números...

print("-" * 50)

# Ejemplo 3: Impares, pero no mayores que 10
lista3 = [1, 3, 5, 7, 9]
contar_impares_mayores_que_10(lista3)
# Salida esperada: Cantidad: 0. No se encontraron números...

print("-" * 50)

# Ejemplo 4: Lista vacía
lista4 = []
contar_impares_mayores_que_10(lista4)
# Salida esperada: Cantidad: 0. No se encontraron números...

print("-" * 50)

# Ejemplo 5: Con números negativos
lista5 = [-5, -1, 0, 11, 23, -15, 7]
contar_impares_mayores_que_10(lista5)
# Salida esperada: Cantidad: 2. Estos números son: [11, 23]