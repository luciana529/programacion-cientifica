def iterar_inverso():
    """
    Itera y muestra números desde 100 hasta 0, disminuyendo el valor del paso.
    Por defecto, el paso es -1 (disminuye de a uno).
    """
    print("--- Iteración en Sentido Inverso (100 a 0) ---")

    # range(inicio, fin, paso)
    # - inicio: El número donde comienza la iteración (inclusive).
    # - fin: El número donde termina la iteración (exclusivo).
    # - paso: El valor por el que se incrementa o decrementa en cada paso.
    #         Para ir hacia atrás, el paso debe ser negativo.

    print("Iterando con paso de -1 (decrementando de 1 en 1):")
    for i in range(100, -1, -1): # Empieza en 100, termina antes de -1 (es decir, en 0), paso -1
        print(i)

    print("\n--- Iteración con un paso diferente (ej. -5) ---")
    print("Iterando con paso de -5 (decrementando de 5 en 5):")
    for i in range(100, -1, -5): # Empieza en 100, termina antes de -1, paso -5
        print(i)

    print("\n--- Iteración con un paso diferente (ej. -10) ---")
    print("Iterando con paso de -10 (decrementando de 10 en 10):")
    for i in range(100, -1, -10): # Empieza en 100, termina antes de -1, paso -10
        print(i)

# Llamar a la función para ejecutar el programa
iterar_inverso()