class Persona:
    """
    Clase que representa a una persona con nombre, edad y DNI.
    Incluye validaciones y métodos para mostrar información y verificar la mayoría de edad.
    """
    
    # Constante para la edad mínima de mayoría de edad (en Argentina, la mayoría es 18)
    MAYORIA_EDAD = 18

    # a. Constructor
    def __init__(self, nombre="", edad=0, dni=""):
        """
        Constructor que inicializa los atributos.
        Los datos se inicializan con valores vacíos o predeterminados.
        """
        # Inicializamos los atributos utilizando los setters para aplicar las validaciones
        self.set_nombre(nombre)
        self.set_edad(edad)
        self.set_dni(dni)

    # ----------------------------------------------------------------------
    # b. Setters y Getters (con validación de entradas)
    # ----------------------------------------------------------------------


    # --- Nombre ---
    def get_nombre(self):
        """Devuelve el nombre de la persona."""
        return self._nombre

    def set_nombre(self, nombre):
        """Asigna el nombre, validando que sea una cadena no vacía."""
        if isinstance(nombre, str) and len(nombre.strip()) > 0:
            self._nombre = nombre.strip().upper()  # Guardamos en mayúsculas para consistencia
        else:
            self._nombre = "SIN NOMBRE ASIGNADO"
            print("AVISO: Nombre no válido o vacío. Asignado valor predeterminado.")

    # --- Edad ---
    def get_edad(self):
        """Devuelve la edad de la persona."""
        return self._edad

    def set_edad(self, edad):
        """Asigna la edad, validando que sea un entero positivo (entre 0 y 120)."""
        if isinstance(edad, int) and 0 <= edad <= 120:
            self._edad = edad
        else:
            self._edad = 0
            print("AVISO: Edad no válida. Debe ser un número entero entre 0 y 120. Asignado 0.")
    
    # --- DNI ---
    def get_dni(self):
        """Devuelve el DNI de la persona."""
        return self._dni

    def set_dni(self, dni):
        """Asigna el DNI, validando que sea una cadena de 8 dígitos."""
        # Un DNI argentino típicamente tiene 8 dígitos.
        dni_str = str(dni).strip()
        
        if len(dni_str) == 8 and dni_str.isdigit():
            self._dni = dni_str
        else:
            self._dni = "00000000"
            print("AVISO: DNI no válido. Debe ser una cadena de 8 dígitos numéricos. Asignado 00000000.")


    # ----------------------------------------------------------------------
    # c. Método mostrar()
    # ----------------------------------------------------------------------

    def mostrar(self):
        """
        Muestra la información completa de la persona.
        """
        print("\n--- DATOS DE LA PERSONA ---")
        print(f"Nombre: {self.get_nombre()}")
        print(f"Edad: {self.get_edad()} años")
        print(f"DNI: {self.get_dni()}")
        print("-" * 28)

    # ----------------------------------------------------------------------
    # d. Método esMayorDeEdad()
    # ----------------------------------------------------------------------

    def esMayorDeEdad(self):
        """
        Devuelve True si la edad es igual o mayor a la mayoría de edad (18), 
        False en caso contrario.
        """
        return self.get_edad() >= Persona.MAYORIA_EDAD


# ----------------------------------------------------------------------
# --- BLOQUE DE PRUEBA ---
# ----------------------------------------------------------------------

print(">>> Creando objetos de prueba <<<")

# 1. Objeto con datos completos y válidos
persona1 = Persona("Ana García", 25, "40123456")
persona1.mostrar()
print(f"¿Es mayor de edad? {persona1.esMayorDeEdad()}")
print("=" * 30)

# 2. Objeto creado con datos iniciales vacíos (usando el constructor por defecto)
persona2 = Persona()
print("\n>>> Modificando datos de persona2 con setters (válidos) <<<")
persona2.set_nombre("Luis Rojas")
persona2.set_edad(17)
persona2.set_dni("50987654")

persona2.mostrar()
print(f"¿Es mayor de edad? {persona2.esMayorDeEdad()}")
print("=" * 30)

# 3. Objeto creado y modificado con datos INVÁLIDOS (probando las validaciones)
persona3 = Persona("Pedro", 30, "123") # DNI inválido en constructor

print("\n>>> Intentando asignar valores inválidos a persona3 <<<")
persona3.set_nombre("")  # Nombre inválido
persona3.set_edad(150)   # Edad inválida
persona3.set_dni("abc12345") # DNI inválido

persona3.mostrar()
print(f"¿Es mayor de edad? {persona3.esMayorDeEdad()}")
