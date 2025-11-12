# Ejercicio 26: Diccionario de información personal
nombre = input("Ingrese su nombre: ")
edad_str = input("Ingrese su edad: ")
direccion = input("Ingrese su dirección: ")
telefono = input("Ingrese su número de teléfono: ")

informacion_personal = {
    'nombre': nombre,
    'edad': edad_str,
    'direccion': direccion,
    'telefono': telefono
}

print(f"{informacion_personal['nombre']} tiene {informacion_personal['edad']} años, vive en {informacion_personal['direccion']} y su número de teléfono es {informacion_personal['telefono']}.")

print("-" * 30)