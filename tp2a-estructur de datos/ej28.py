sistema_escolar_ipet_correcto = {
    'Tecnico en Programacion': {
        'nombre': 'Técnico en Programación',
        'precio': 1500,
        'detalles': {
            'profesor': 'Lic. Ana Pérez',
            'contacto': 'ana.perez@ipet1308.edu.ar',
            'lista_alumnos_totales': ['Juan Gómez', 'María López', 'Carlos Ruiz', 'Laura Vargas'],
            'evaluacion_promedio': 7.5
        }
    },
    'Tecnico en Electronica': {
        'nombre': 'Técnico en Electrónica',
        'precio': 1200,
        'detalles': {
            'profesor': 'Ing. Pedro Fernández',
            'contacto': 'pedro.fernandez@ipet1308.edu.ar',
            'lista_alumnos_totales': ['Sofía Martínez', 'Diego Sánchez', 'Elena Castro'],
            'evaluacion_promedio': 6.8
        }
    }
}

print("Sistema Escolar IPET 1308 (Estructura Correcta):")
for carrera, info_carrera in sistema_escolar_ipet_correcto.items():
    print(f"\nCarrera: {info_carrera['nombre']}")
    print(f"  Precio: ${info_carrera['precio']}")
    print("  Detalles:")
    for clave_detalle, valor_detalle in info_carrera['detalles'].items():
        print(f"    {clave_detalle.capitalize()}: {valor_detalle}")