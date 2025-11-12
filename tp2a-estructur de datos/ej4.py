# Ejercicio 4: Programa para comparar dos listas

def comparar_listas(lista1, lista2):
    """Compara dos listas y dice si la primera es menor que la segunda."""
    if lista1 < lista2:
        print(f"La lista {lista1} es menor que la lista {lista2}.")
    else:
        print(f"La lista {lista1} no es menor que la lista {lista2}.")

# Asignación de dos listas
lista_a = [5, 10, 1]
lista_b = [5, 10, 5]

# Llamada a la función para comparar las listas
comparar_listas(lista_a, lista_b)

print("-" * 30)