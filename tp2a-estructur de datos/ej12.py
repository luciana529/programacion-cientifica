# Ejercicio 12: Pedir al usuario que ingrese por teclado una lista de 3 elementos

def ingresar_lista_3_elementos():
    """Pide al usuario que ingrese una lista de 3 elementos."""
    lista_usuario = []
    print("Ingrese 3 elementos para la lista:")
    for i in range(3):
        elemento = input(f"Elemento {i+1}: ")
        lista_usuario.append(elemento)
    return lista_usuario

# Obtener la lista del usuario
lista_ingresada = ingresar_lista_3_elementos()
print(f"La lista ingresada es: {lista_ingresada}")

print("-" * 30)