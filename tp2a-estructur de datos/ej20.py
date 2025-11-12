# Ejercicio 20: Copiar elementos de una tupla en una tupla nueva
tuple1_copia = (11, 22, 33, 44, 55, 66)
nueva_tupla = tuple1_copia[3:5]  # Slicing para obtener los elementos en los índices 3 y 4
print(f"Tupla original: {tuple1_copia}")
print(f"Nueva tupla con elementos 44 y 55: {nueva_tupla}")

print("-" * 30)