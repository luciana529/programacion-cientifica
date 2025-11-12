# Ejercicio 27: Precios de frutas
precios_frutas = {
    'manzana': 2.5,
    'banana': 1.0,
    'naranja': 1.8,
    'uva': 3.2
}

fruta_usuario = input("Ingrese el nombre de una fruta: ").lower()
try:
    kilos_usuario = float(input("Ingrese el número de kilos: "))
    if fruta_usuario in precios_frutas:
        precio_total = precios_frutas[fruta_usuario] * kilos_usuario
        print(f"El precio de {kilos_usuario} kilos de {fruta_usuario} es: ${precio_total:.2f}")
    else:
        print(f"La fruta '{fruta_usuario}' no está en la lista de precios.")
except ValueError:
    print("Por favor, ingrese un número válido para los kilos.")

print("-" * 30)
