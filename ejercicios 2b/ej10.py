def contar_multiplos_de_3_y_mayores_que_15(lista_numeros):
 
    conteo = 0
    numeros_encontrados = [] # Opcional: para listar los números que cumplen la condición

    for numero in lista_numeros:
        # Condición 1: El número es múltiplo de 3 (resto de la división por 3 es 0)
        # Condición 2: El número es mayor que 15
        if numero % 3 == 0 and numero > 15:
            conteo += 1
            numeros_encontrados.append(numero) # Agrega el número a la lista

    print(f"\nLa lista de números es: {lista_numeros}")
    print(f"Cantidad de números múltiplos de 3 y mayores que 15: {conteo}")

    if conteo > 0:
        print(f"Estos números son: {numeros_encontrados}")
    else:
        print("No se encontraron números que cumplan la condición.")

    return conteo


lista1 = [3, 6, 9, 12, 15, 18, 21, 25, 30, 33, 40]
contar_multiplos_de_3_y_mayores_que_15(lista1)



