def contar_vocales(frase):
    # Inicializamos un diccionario para almacenar el conteo de cada vocal
    # Aseguramos que todas las vocales estén presentes con conteo inicial de 0
    conteo_vocales = {'a': 0, 'e': 0, 'i': 0, 'o': 0, 'u': 0}

    # Convertimos la frase a minúsculas para un conteo no sensible a mayúsculas/minúsculas
    frase_minusculas = frase.lower()

    # Iteramos sobre cada caracter en la frase
    for caracter in frase_minusculas:
        # Si el caracter es una vocal y está en nuestro diccionario, incrementamos su conteo
        if caracter in conteo_vocales:
            conteo_vocales[caracter] += 1

    return conteo_vocales

frase1 = "hola mundo"
resultado1 = contar_vocales(frase1)
print(f"Entrada: '{frase1}'")
print(f"Salida: {resultado1}")