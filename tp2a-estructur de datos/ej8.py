# Ejercicio 8: Programa para preguntar números ganadores de la lotería primitiva y mostrarlos ordenados

def obtener_numeros_ganadores():
    """Pregunta al usuario los números ganadores de la lotería primitiva y los devuelve en una lista."""
    numeros_ganadores = []
    print("Ingrese los 6 números ganadores de la lotería primitiva (entre 1 y 49):")
    for i in range(6):
        while True:
            try:
                numero = int(input(f"Número {i+1}: "))
                if 1 <= numero <= 49 and numero not in numeros_ganadores:
                    numeros_ganadores.append(numero)
                    break
                elif numero in numeros_ganadores:
                    print("Ese número ya lo ingresó. Intente de nuevo.")
                else:
                    print("El número debe estar entre 1 y 49. Intente de nuevo.")
            except ValueError:
                print("Entrada inválida. Por favor, ingrese un número entero.")
    return numeros_ganadores

# Obtener los números ganadores del usuario
ganadores = obtener_numeros_ganadores()

# Ordenar la lista de menor a mayor
ganadores.sort()

# Mostrar los números ordenados
print(f"Los números ganadores de la lotería primitiva (ordenados) son: {ganadores}")

print("-" * 30)