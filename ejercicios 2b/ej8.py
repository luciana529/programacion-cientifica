def obtener_mensaje_por_puntos(puntos):
    if puntos > 10000:
        return "Genial, lo has hecho fenomenal."
    elif puntos >= 6000:
        return "Excelente, eres muy dedicado."
    elif puntos >= 3000:
        
        return "Muy bien, sigue así de constante."
    elif puntos >= 1000:
        return "Bien, sigue aprendiendo."
    else: # puntos < 1000
        return "Es un buen comienzo, no pares."

# --- Lógica principal del programa ---

print("--- Generador de Mensajes por Puntos ---")

while True:
    try:
        # Solicitar al usuario que ingrese la cantidad de puntos
        puntos_acumulados = int(input("Ingrese la cantidad de puntos acumulados por el usuario: "))

        # Validar que los puntos sean un número no negativo
        if puntos_acumulados < 0:
            print("La cantidad de puntos no puede ser negativa. Intente de nuevo.")
        else:
            break # Salir del bucle si la entrada es válida
    except ValueError:
        # Manejar el error si el usuario no ingresa un número entero
        print("Entrada inválida. Por favor, ingrese un número entero para los puntos.")

# Obtener el mensaje correspondiente
mensaje_a_enviar = obtener_mensaje_por_puntos(puntos_acumulados)

# Mostrar el mensaje al usuario
print(f"\nPara {puntos_acumulados} puntos, el mensaje es:")
print(f"'{mensaje_a_enviar}'")
