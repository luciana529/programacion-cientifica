# Ejercicio 11: Programa para pedir una palabra y mostrar si es un palíndromo

def es_palindromo(palabra):
    """Verifica si una palabra es un palíndromo (se lee igual al revés)."""
    palabra = palabra.lower().replace(" ", "")  # Convertir a minúsculas y eliminar espacios
    return palabra == palabra[::-1]

# Pedir al usuario que ingrese una palabra
palabra_usuario = input("Ingrese una palabra: ")

# Verificar si es un palíndromo y mostrar el resultado
if es_palindromo(palabra_usuario):
    print(f"La palabra '{palabra_usuario}' es un palíndromo.")
else:
    print(f"La palabra '{palabra_usuario}' no es un palíndromo.")

print("-" * 30)
