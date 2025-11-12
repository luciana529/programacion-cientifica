class Triangulo:

    def __init__(self, lado1, lado2, lado3):
            self.lado1 = lado1
            self.lado2 = lado2
            self.lado3 = lado3
            self.es_valido = True

            
    def imprimir_lado_mayor(self):
       
        # Usamos la función max() para encontrar el lado mayor
        lado_mayor = max(self.lado1, self.lado2, self.lado3)
        print(f"El lado de mayor tamaño es: {lado_mayor}")

    def obtener_tipo(self):
        """
        Determina y devuelve el tipo de triángulo que es (equilátero, isósceles o escaleno).
        
        Returns:
            str: El tipo de triángulo.
        """
            
        if self.lado1 == self.lado2 and self.lado2 == self.lado3:
            return "Equilátero (todos los lados iguales)"
        elif self.lado1 == self.lado2 or self.lado1 == self.lado3 or self.lado2 == self.lado3:
            return "Isósceles (dos lados iguales)"
        else:
            return "Escaleno (todos los lados diferentes)"

    def imprimir_tipo(self):
        """
        Imprime el tipo de triángulo que es.
        """
       
        tipo = self.obtener_tipo()
        print(f"El triángulo es de tipo: {tipo}")


# --- Bloque principal para probar la clase ---

print("--- Cálculo de Triángulo Interactivo ---")

try:
    # 1. Pedir el primer lado
    # Usamos float() para asegurarnos de que el valor sea numérico, 
    # permitiendo decimales.
    l1 = float(input("Ingrese la longitud del Lado 1: "))
    
    # 2. Pedir el segundo lado
    l2 = float(input("Ingrese la longitud del Lado 2: "))
    
    # 3. Pedir el tercer lado
    l3 = float(input("Ingrese la longitud del Lado 3: "))
    
    print("-" * 35)

    # 4. Crear la instancia del triángulo con los datos ingresados
    triangulo_manual = Triangulo(l1, l2, l3)

    # 5. Ejecutar los métodos
    if triangulo_manual.es_valido:
        triangulo_manual.imprimir_lado_mayor()
        triangulo_manual.imprimir_tipo()

except ValueError:
    # Manejar el error si el usuario no ingresa un número válido
    print("\n¡ATENCIÓN! Error de entrada. Asegúrese de ingresar solo números (ej: 5 o 5.5).")

print("-" * 35)