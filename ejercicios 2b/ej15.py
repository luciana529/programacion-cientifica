def calcular_precio_manzanas():
    """
    Calcula el precio final a pagar por las manzanas aplicando descuentos
    según la cantidad de kilos comprados.
    """
    print("--- Calculadora de Precio de Manzanas con Descuento ---")

    # 1. Obtener el precio por kilo
    while True:
        try:
            precio_por_kilo = float(input("Ingrese el precio por kilo de manzanas: $"))
            if precio_por_kilo <= 0:
                print("El precio por kilo debe ser un valor positivo. Intente de nuevo.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número para el precio.")

    # 2. Obtener el peso (kilos comprados)
    while True:
        try:
            peso_comprado = float(input("Ingrese el peso (en kilos) de manzanas compradas: "))
            if peso_comprado <= 0:
                print("El peso debe ser un valor positivo. Intente de nuevo.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número para el peso.")

    # 3. Determinar el porcentaje de descuento
    porcentaje_descuento = 0.0

    if peso_comprado > 10.0: # Más de 10 kilos
        porcentaje_descuento = 0.20 # 20%
    elif peso_comprado > 5.0: # De 5.01 a 10.00 kilos
        porcentaje_descuento = 0.15 # 15%
    elif peso_comprado > 2.0: # De 2.01 a 5.00 kilos
        porcentaje_descuento = 0.10 # 10%
    else: # De 0 a 2.00 kilos
        porcentaje_descuento = 0.0 # 0%

    # 4. Calcular el precio bruto
    precio_bruto = precio_por_kilo * peso_comprado

    # 5. Calcular el descuento y el precio final
    monto_descuento = precio_bruto * porcentaje_descuento
    precio_final = precio_bruto - monto_descuento

    print(f"\nResumen de la compra:")
    print(f"Precio por kilo: ${precio_por_kilo:.2f}")
    print(f"Kilos comprados: {peso_comprado:.2f} kg")
    print(f"Precio bruto: ${precio_bruto:.2f}")
    print(f"Porcentaje de descuento aplicado: {porcentaje_descuento * 100:.0f}%")
    print(f"Monto del descuento: ${monto_descuento:.2f}")
    print(f"El valor final a pagar es: ${precio_final:.2f}")

# Llamar a la función para ejecutar el programa
calcular_precio_manzanas()