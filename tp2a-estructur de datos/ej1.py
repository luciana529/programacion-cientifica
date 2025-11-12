# Ejercicio 1: Evaluación de expresiones con listas anidadas y vacías

resultado_1_1 = [1][0]
print(f"Resultado de [1][0]: {resultado_1_1}")


try:
    resultado_1_2 = [][0]
    print(f"Resultado de [][]0]: {resultado_1_2}")
except IndexError as e:
    print(f"Resultado de [][0]: Genera un error: {e}")

print("-" * 30)