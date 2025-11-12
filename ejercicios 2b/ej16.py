def generar_fibonacci_hasta_x():

    while True:
        try:
            limite_x = int(input("Ingrese un número entero positivo (X) como límite para la sucesión de Fibonacci: "))
            if limite_x <= 0:
                print("El límite (X) debe ser un entero positivo. Intente de nuevo.")
            else:
                break # Salir del bucle si la entrada es válida
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")

    # Casos base de la sucesión de Fibonacci
    # F(0) = 0, F(1) = 1, F(2) = 1, F(3) = 2, ...

    a, b = 0, 1 # Inicializamos los dos primeros términos de Fibonacci
    sucesion = [] # Lista para almacenar la sucesión

    if limite_x >= 0: # Si el límite es 0 o más, el primer término (0) siempre está.
        sucesion.append(a)

    # Generar la sucesión hasta que el siguiente término exceda el límite
    while b <= limite_x:
        sucesion.append(b)
        a, b = b, a + b # Actualizamos a y b para el siguiente término

    print(f"\nSucesión de Fibonacci hasta el número {limite_x}:")
    print(sucesion)

# Llamar a la función para ejecutar el programa
generar_fibonacci_hasta_x()