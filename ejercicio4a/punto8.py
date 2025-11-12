class Cuenta:
    def __init__(self, titular, cantidad):
        """
        Inicializa los atributos titular y cantidad.
        
        Args:
            titular (str): Nombre del titular de la cuenta.
            cantidad (float): Saldo actual de la cuenta.
        """
        self.titular = titular
        # Aseguramos que la cantidad sea un número
        self.cantidad = float(cantidad)
        
    def imprimir_datos(self):
        """
        Método para imprimir los datos básicos de la cuenta.
        """
        print(f"Titular: {self.titular}")
        print(f"Cantidad (Saldo): ${self.cantidad:.2f}")

# ----------------------------------------------------------------------

class CajaAhorro(Cuenta):
    """
    Subclase que hereda de Cuenta.
    """
    
    def __init__(self, titular, cantidad):
        # Hereda los atributos de la clase padre (Cuenta)
        super().__init__(titular, cantidad)
        

    def mostrar_informacion(self):
        """
        Método para mostrar toda la información de la Caja de Ahorro.
        """
        print("\n--- INFORMACIÓN DE CAJA DE AHORRO ---")
        self.imprimir_datos()
        # Se podría añadir información específica aquí, si la hubiera.

# ----------------------------------------------------------------------

class PlazoFijo(Cuenta):
    """
    Subclase que hereda de Cuenta y añade atributos propios (plazo e interés).
    """
    def __init__(self, titular, cantidad, plazo, interes):
        # 1. Heredar atributos de la clase padre
        super().__init__(titular, cantidad)
        
        # 2. Atributos propios de PlazoFijo
        self.plazo = int(plazo)
        self.interes = float(interes)
        
    def calcular_interes(self):
        """
        Calcula y devuelve el importe total del interés ganado: (cantidad * interés / 100).
        """
        # Fórmula: (Saldo * Tasa de Interés) / 100
        interes_ganado = (self.cantidad * self.interes) / 100
        return interes_ganado

    def mostrar_informacion(self):
        """
        Muestra la información del Plazo Fijo, incluyendo el interés calculado.
        """
        interes_ganado = self.calcular_interes()
        
        print("\n--- INFORMACIÓN DE PLAZO FIJO ---")
        # Muestra datos heredados
        self.imprimir_datos()
        
        # Muestra atributos propios
        print(f"Plazo: {self.plazo} días")
        print(f"Tasa de Interés: {self.interes}%")
        
        # Muestra el resultado de la operación
        print(f"Total de Interés Ganado: ${interes_ganado:.2f}")

# ----------------------------------------------------------------------
# --- BLOQUE PRINCIPAL DE EJECUCIÓN ---
# ----------------------------------------------------------------------

print(">>> Creando objetos de las subclases <<<")

# 1. Crear un objeto de la subclase CajaAhorro
caja_ahorro1 = CajaAhorro("Elena Rodríguez", 15000.75)

# 2. Probar los métodos de CajaAhorro

caja_ahorro1.mostrar_informacion()


# 3. Crear un objeto de la subclase PlazoFijo
# (Titular, Cantidad, Plazo en días, Tasa de Interés)
plazo_fijo1 = PlazoFijo("Martín Gómez", 50000, 90, 1.5)

# 4. Probar el método de PlazoFijo
plazo_fijo1.mostrar_informacion()

# Otro ejemplo de PlazoFijo
plazo_fijo2 = PlazoFijo("Sofía López", 120000, 365, 5.0)
plazo_fijo2.mostrar_informacion()