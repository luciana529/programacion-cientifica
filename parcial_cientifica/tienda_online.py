catalogo_productos = {
    'laptop_gamer_pro': {
        'nombre': 'Laptop Gamer Pro 15',
        'precio': 1500.00,
        'stock': 10,
        'especificaciones': {
            'procesador': 'Intel i7',
            'ram_gb': 16,
            'almacenamiento_gb': 512,
            'tarjeta_grafica': 'NVIDIA RTX 3060'
        }
    },
    'smartphone_ultra': {
        'nombre': 'Smartphone Ultra X',
        'precio': 899.99,
        'stock': 25,
        'especificaciones': {
            'pantalla_pulgadas': 6.5,
            'camara_mp': 108,
            'bateria_mah': 4500
        }
    },
    'teclado_mecanico': {
        'nombre': 'Teclado Mecánico RGB',
        'precio': 120.50,
        'stock': 50,
        'tipo_switch': 'Marrón'
    }
}

print("--- Catálogo de Productos ---")
print(f"Nombre de la Laptop: {catalogo_productos['laptop_gamer_pro']['nombre']}")
print(f"Precio del Smartphone: {catalogo_productos['smartphone_ultra']['precio']}$")
print(f"Procesador de la Laptop: {catalogo_productos['laptop_gamer_pro']['especificaciones']['procesador']}")

# Iterar sobre los productos
print("\n--- Detalles de Productos ---")
for id_producto, detalles in catalogo_productos.items():
    print(f"\nID: {id_producto}")
    print(f"  Nombre: {detalles['nombre']}")
    print(f"  Precio: {detalles['precio']}$")
    print(f"  Stock: {detalles['stock']} unidades")
    
    if 'especificaciones' in detalles:
        print("  Especificaciones:")
        for clave_esp, valor_esp in detalles['especificaciones'].items():
            print(f"    - {clave_esp.replace('_', ' ').title()}: {valor_esp}")