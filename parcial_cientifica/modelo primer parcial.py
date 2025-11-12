
inventario = []

def cargar_producto():
    """
    Función para agregar un nuevo socio a la lista.
    Pide al usuario el nombre, la edad y el número de socio.
    """
    print("\n--- cargar producto ---")
    nombre = input("Ingrese el nombre del producto: ")
    precio = input("Ingrese el precio del producto: ")
    cantidad = input("Ingrese el cantidad disponible: ")

    # Crear un diccionario para el nuevo socio
    nuevo_producto = {
        'nombre':nombre,
        'precio': precio,
        'cantidad': cantidad
    }
    
    # Agregar el nuevo socio a la lista global
    inventario.append(cargar_producto)
    print(f"producto '{nombre}' agregado exitosamente.")

from tienda_online import catalogo_productos

def mostrar_lista_productos():
    """
    Función para mostrar el catálogo completo de productos.
    """
    print("\n--- Lista de productos ---")
    
    # Aquí accedes a catalogo_productos que fue importado
    if not catalogo_productos:
        print("No hay productos registrados aún.")
        return

    for id_producto, detalles_producto in catalogo_productos.items():
        print(f"\nProducto ID: {id_producto}")
        print(f"  Nombre: {detalles_producto.get('nombre', 'N/A')}")
        print(f"  Precio: {detalles_producto.get('precio', 'N/A')}")
        
        # Manejo de 'cantidad' o 'stock'
        if 'cantidad' in detalles_producto:
            print(f"  Cantidad: {detalles_producto['cantidad']}")
        elif 'stock' in detalles_producto:
            print(f"  Stock: {detalles_producto['stock']}")
        else:
            print("  Cantidad/Stock: N/A") # Si ninguna de las dos claves existe

        if 'especificaciones' in detalles_producto:
            print("  Especificaciones:")
            for clave_esp, valor_esp in detalles_producto['especificaciones'].items():
                print(f"    - {clave_esp.replace('_', ' ').title()}: {valor_esp}")
        else:
            print("  No hay especificaciones detalladas.")


 
def buscar_producto_por_nombre():
    """
    Función para buscar un socio por su nombre (búsqueda exacta).
    Muestra los datos del socio si lo encuentra.
    """
    print("\n--- Buscar producto por Nombre ---")
    nombre_buscado = input("Ingrese el nombre del producto a buscar: ")
    
    encontrado = False
    for nombre in catalogo_productos:
        # Búsqueda exacta y sensible a mayúsculas/minúsculas
        if nombre in catalogo_productos == nombre_buscado:
            print("\nproducto encontrado:")
            print(f"  Nombre: {inventario['nombre']}")
            print(f"  precio: {inventario['precio']}")
            print(f"  cantidad: {inventario['cantidad']}")
            encontrado = True
            break # Terminamos la búsqueda una vez encontrado
    
    if not encontrado:
        print(f"No se encontró ningún producto con el nombre '{nombre_buscado}'.")

def mostrar_menu():
    """
    Función que imprime el menú de opciones.
    """
    print("\n--- Menú de Gestión de inventario ---")
    print("1. Agregar producto")
    print("2. Mostrar lista de productoss")
    print("3. Buscar producto por nombre")
    print("4. Salir")
    print("----------------------------------")

def main():
    """
    Función principal que ejecuta el bucle del programa.
    Maneja la selección del menú y llama a las funciones correspondientes.
    """
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == '1':
            cargar_producto()
        elif opcion == '2':
            mostrar_lista_productos()
        elif opcion == '3':
            buscar_producto_por_nombre()
        elif opcion == '4':
            print("¡Gracias por usar la aplicación! Hasta luego.")
            break # Sale del bucle y termina el programa
        else:
            print("Opción no válida. Por favor, intente de nuevo.")

# Punto de entrada del programa
if __name__ == "__main__":
    main()