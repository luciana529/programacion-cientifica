def calcular_suma_serie_armonica():
    """
    Calcula y muestra la suma de los primeros n términos de la serie armónica:
    1/1 + 1/2 + 1/3 + ... + 1/n
    """
    print("--- Calculadora de la Serie Armónica ---")

    while True:
        try:
            n = int(input("Ingrese un número entero positivo (n) para la serie: "))
            if n <= 0:
                print("El número 'n' debe ser un entero positivo. Intente de nuevo.")
            else:
                break # Salir del bucle si la entrada es válida
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")

    suma_total = 0.0 # Usamos float para asegurar precisión en la suma de fracciones

    # Iteramos desde 1 hasta n (inclusive)
    for i in range(1, n + 1):
        suma_total += 1 / i # Sumamos la fracción 1/i

    print(f"\nLa suma de los primeros {n} términos de la serie es: {suma_total}")

# Llamar a la función para ejecutar el programa
calcular_suma_serie_armonica()