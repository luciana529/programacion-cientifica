# Ejercicio 9: Programa para almacenar y mostrar números del 1 al 10 en orden inverso separados por comas

numeros_1_al_10 = list(range(1, 11))
numeros_inverso = numeros_1_al_10[::-1]
print("Números del 1 al 10 en orden inverso separados por comas:", ", ".join(map(str, numeros_inverso)))

print("-" * 30)