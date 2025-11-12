# Ejercicio 10: Convertir la lista a=[1,[2,[3,4]],5] en [1,[2,[3, 4],[6,7]], 5]

a = [1, [2, [3, 4]], 5]
# Para modificar la lista anidada, accedemos a ella directamente y le agregamos la nueva lista.
a[1][1].append([6, 7])
print(f"Lista a modificada: {a}")