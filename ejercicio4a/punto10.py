class Persona:
    """Clase simplificada para el titular de la cuenta."""
    def __init__(self, nombre):
        self.nombre = nombre

    def __str__(self):
        return self.nombre
class Cuenta:
    """
    Clase que representa una cuenta bancaria con un titular (Persona) y un saldo (cantidad).
    """

    # a. Constructor
    def __init__(self, titular, cantidad=0.0):
        """
        Constructor que inicializa el titular (obligatorio) y la cantidad (opcional).
        
        Args:
            titular (Persona): Objeto Persona que es el titular de la cuenta.
            cantidad (float): Saldo inicial de la cuenta (por defecto 0.0).
        """
        # Inicializamos el atributo 'oculto' _titular
        self._titular = titular
        
        # Inicializamos el atributo 'oculto' _cantidad. 
        # Si la cantidad inicial es negativa, la establecemos en 0.
        self._cantidad = cantidad if cantidad >= 0 else 0.0

    # ----------------------------------------------------------------------
    # b. Setters y Getters
    # ----------------------------------------------------------------------

    # --- Titular (solo lectura, no se puede cambiar el titular directamente) ---
    
    def get_titular(self):
        """Devuelve el objeto Persona titular."""
        return self._titular
    
    # NOTA: No se incluye un set_titular ya que en la vida real, 
    # cambiar el titular requiere procesos ajenos a un simple setter.

    # --- Cantidad (solo lectura y modificación indirecta) ---

    def get_cantidad(self):
        """Devuelve el saldo actual de la cuenta."""
        return self._cantidad

    # NOTA: No se incluye un set_cantidad. La cantidad solo se modifica
    # a través de los métodos ingresar() y retirar().

    # ----------------------------------------------------------------------
    # c. Método mostrar()
    # ----------------------------------------------------------------------
    
    def mostrar(self):
        """
        Muestra los datos de la cuenta.
        """
        print("\n--- DATOS DE LA CUENTA ---")
        print(f"Titular: {self.get_titular()}")
        print(f"Saldo Actual: ${self.get_cantidad():.2f}")
        print("-" * 28)

    # ----------------------------------------------------------------------
    # d. Método ingresar(cantidad)
    # ----------------------------------------------------------------------
    
    def ingresar(self, cantidad):
        """
        Ingresa una cantidad a la cuenta. No hace nada si la cantidad es negativa.
        
        Args:
            cantidad (float): Monto a ingresar.
        """
        cantidad = float(cantidad)
        if cantidad > 0:
            self._cantidad += cantidad
            print(f"[INGRESO] Se ha ingresado ${cantidad:.2f}. Nuevo saldo: ${self.get_cantidad():.2f}")
        else:
            print("[ALERTA] No se puede ingresar una cantidad negativa o cero.")
            
    # ----------------------------------------------------------------------
    # e. Método retirar(cantidad)
    # ----------------------------------------------------------------------

    def retirar(self, cantidad):
        """
        Retira una cantidad de la cuenta. La cuenta puede quedar en números rojos.
        
        Args:
            cantidad (float): Monto a retirar.
        """
        cantidad = float(cantidad)
        if cantidad > 0:
            self._cantidad -= cantidad
            print(f"[RETIRO] Se ha retirado ${cantidad:.2f}. Saldo actual: ${self.get_cantidad():.2f}")
            
            # Mensaje opcional si está en números rojos
            if self.get_cantidad() < 0:
                print("¡ATENCIÓN! La cuenta se encuentra en números rojos (saldo negativo).")
        else:
            print("[ALERTA] La cantidad a retirar debe ser positiva.")

# ----------------------------------------------------------------------
# --- BLOQUE DE PRUEBA Y EJECUCIÓN ---
# ----------------------------------------------------------------------

# 1. Crear objetos Persona
titular1 = Persona("Ana López")
titular2 = Persona("Carlos Ruiz")

# 2. Crear objetos Cuenta
# Cuenta 1: Sin cantidad inicial (por defecto 0.0)
cuenta1 = Cuenta(titular=titular1)

# Cuenta 2: Con cantidad inicial
cuenta2 = Cuenta(titular=titular2, cantidad=500.0)

# --- Operaciones con Cuenta 1 (Ana López) ---
print("\n--- OPERACIONES CON CUENTA DE ANA LÓPEZ ---")
cuenta1.mostrar()
cuenta1.ingresar(1200.50)
cuenta1.mostrar()
cuenta1.retirar(100.0)
cuenta1.ingresar(-50.0) # Intento de ingreso negativo (no debe hacer nada)
cuenta1.mostrar()

# --- Operaciones con Cuenta 2 (Carlos Ruiz) ---
print("\n--- OPERACIONES CON CUENTA DE CARLOS RUIZ ---")
cuenta2.mostrar()
cuenta2.retirar(750.00) # Dejará la cuenta en números rojos
cuenta2.mostrar()
cuenta2.ingresar(300.00)
cuenta2.mostrar()