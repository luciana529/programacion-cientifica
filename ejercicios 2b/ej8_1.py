def calcular_area_perimetro_triangulo_rectangulo_sencillo():
    """
    Calcula el área y el perímetro de un triángulo rectángulo
    asumiendo que los lados ingresados son correctos.
    """
    print("--- Calculadora de Área y Perímetro de Triángulo Rectángulo (Sencilla) ---")

    # Solicitar los tres lados
    # Asumimos que el usuario sabe cuál es la hipotenusa (el lado más largo)
    # y que los otros dos son los catetos.
    # Pediremos cateto1, cateto2 y luego hipotenusa.
    # Opcionalmente, podemos pedir los tres y que el usuario los ordene.
    # Para la sencillez, pediremos cateto1 y cateto2 (base y altura) y la hipotenusa.

    cateto1 = float(input("Ingrese la longitud del primer cateto (base): "))
    cateto2 = float(input("Ingrese la longitud del segundo cateto (altura): "))
    hipotenusa = float(input("Ingrese la longitud de la hipotenusa: "))

    # Calcular Área: (base * altura) / 2
    area = (cateto1 * cateto2) / 2.0

    # Calcular Perímetro: suma de los tres lados
    perimetro = cateto1 + cateto2 + hipotenusa

    print(f"\nEl área del triángulo es {area:.1f} cm²")
    print(f"El perímetro del triángulo es {perimetro:.1f} cm")

# Llamar a la función para ejecutar el programa
calcular_area_perimetro_triangulo_rectangulo_sencillo()