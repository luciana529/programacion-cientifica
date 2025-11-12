# Ejercicio 2: Asignación de copias de listas

x = [1, 2, 3]
y_slice = x[:]
y_concat = x + []

print(f"Lista original x: {x}")
print(f"Copia y con slicing y[:]: {y_slice}")
print(f"Copia y con concatenación y + []: {y_concat}")

#  ambas formas crean una nueva lista con los mismos elementos que x.

# ¿Por qué?
# y = x[:] crea una copia superficial (shallow copy) de la lista x. Esto significa que se
# crea un nuevo objeto lista, pero los elementos dentro de la lista (que en este caso
# son inmutables como los enteros) son referenciados desde la lista original.

# y = x + [] también crea una nueva lista. La operación de concatenación (+) entre una
# lista y una lista vacía ([]) resulta en la creación de una nueva lista que contiene
# todos los elementos de la primera lista.

# Es importante destacar que si la lista contuviera objetos mutables (como otras listas),
# una copia superficial haría que ambas listas compartieran referencias a esos objetos.
# Para una copia profunda (donde todos los objetos anidados también se copian), se
# usaría la función copy.deepcopy() del módulo copy.

print("-" * 30)
