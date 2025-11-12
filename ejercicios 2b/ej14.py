def calcular_precio_final():
    """
    Calcula el precio final a pagar por el cliente en un almacén,
    aplicando un descuento si el precio original es mayor a $200.
    """
    print("--- Calculadora de Precios con Descuento ---")

    while True:
        try:
            precio_original = float(input("Ingrese el precio original del producto: $"))
            if precio_original < 0:
                print("El precio no puede ser negativo. Por favor, ingrese un valor positivo.")
            else:
                break # Salir del bucle si la entrada es válida y positiva
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número para el precio.")

    # Definir el umbral del descuento y el porcentaje
    umbral_descuento = 200
    porcentaje_descuento = 0.20 # 20% como decimal

    precio_final = precio_original

    if precio_original > umbral_descuento:
        descuento = precio_original * porcentaje_descuento
        precio_final = precio_original - descuento
        print(f"\n¡Felicidades! Se ha aplicado un descuento del 20% (${descuento:.2f}).")
    else:
        print("\nNo se aplica descuento.")

    print(f"El valor final a pagar por el cliente es: ${precio_final:.2f}")

# Llamar a la función para ejecutar el programa
calcular_precio_final()