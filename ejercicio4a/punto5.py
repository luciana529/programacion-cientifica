class Calculadora:    
    def __init__(self, valor1, valor2):
        """
        Método constructor que inicializa los dos valores enteros.
        
        Args:
            valor1 (int): Primer valor entero.
            valor2 (int): Segundo valor entero.
        """
        # Almacenamos los valores como atributos de la instancia
        self.v1 = valor1
        self.v2 = valor2
        print(f"Calculadora inicializada con valores: {self.v1} y {self.v2}")
        print("-" * 30)

    def sumar(self):
        """
        Calcula e imprime la suma de los dos valores.
        """
        resultado = self.v1 + self.v2
        print(f"La suma ({self.v1} + {self.v2}) es: {resultado}")

    def restar(self):
        """
        Calcula e imprime la resta (v1 - v2) de los dos valores.
        """
        resultado = self.v1 - self.v2
        print(f"La resta ({self.v1} - {self.v2}) es: {resultado}")

    def multiplicar(self):
        """
        Calcula e imprime la multiplicación de los dos valores.
        """
        resultado = self.v1 * self.v2
        print(f"La multiplicación ({self.v1} * {self.v2}) es: {resultado}")

    def dividir(self):
        """
        Calcula e imprime la división (v1 / v2) de los dos valores, 
        incluyendo manejo de división por cero.
        """
        if self.v2 != 0:
            # Usamos el operador de división flotante '/' para obtener un resultado preciso
            resultado = self.v1 / self.v2
            print(f"La división ({self.v1} / {self.v2}) es: {resultado:.2f}") # Formateo a 2 decimales
        else:
            print(f"La división ({self.v1} / {self.v2}) NO es posible: División por cero.")


# --- Bloque principal para la interacción con el usuario ---

print("--- Inicialización de la Calculadora ---")

try:
    # 1. Pedir los dos valores enteros al usuario
    num1 = int(input("Ingrese el primer valor entero (v1): "))
    num2 = int(input("Ingrese el segundo valor entero (v2): "))
    
    # 2. Crear una instancia de la clase Calculadora. 
    # Los valores se pasan al método __init__ automáticamente.
    mi_calculadora = Calculadora(num1, num2)

    # 3. Llamar a cada método para realizar las operaciones e imprimir los resultados
    print("--- Resultados de las Operaciones ---")
    mi_calculadora.sumar()
    mi_calculadora.restar()
    mi_calculadora.multiplicar()
    mi_calculadora.dividir()
    print("-" * 30)

except ValueError:
    # Captura el error si el usuario no ingresa un número entero
    print("\n¡ERROR! Debe ingresar únicamente valores enteros.")