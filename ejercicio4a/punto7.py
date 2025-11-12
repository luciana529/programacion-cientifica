class Universidad:
    """
    Clase para almacenar el nombre de la Universidad.
    """
    def __init__(self, nombre):
        """
        Inicializa el nombre de la universidad.
        
        Args:
            nombre (str): El nombre de la universidad (e.g., "UNAM").
        """
        self.nombre = nombre
        
    def obtener_nombre(self):
        """Devuelve el nombre de la universidad."""
        return self.nombre


class Carrera:
    """
    Clase para almacenar la especialidad o carrera del estudiante.
    """
    def __init__(self, especialidad):
        """
        Inicializa la especialidad.
        
        Args:
            especialidad (str): El nombre de la carrera (e.g., "Ingeniería de Sistemas").
        """
        self.especialidad = especialidad

    def obtener_especialidad(self):
        """Devuelve el nombre de la especialidad."""
        return self.especialidad


class Estudiante:
    """
    Clase principal que representa al estudiante y contiene referencias
    a las clases Universidad y Carrera.
    """
    def __init__(self, nombre, edad, universidad, carrera):
        """
        Inicializa el estudiante.
        
        Args:
            nombre (str): Nombre del estudiante.
            edad (int): Edad del estudiante.
            universidad (Universidad): Una instancia del objeto Universidad.
            carrera (Carrera): Una instancia del objeto Carrera.
        """
        self.nombre = nombre
        self.edad = edad
        # Atributos que son instancias de otras clases (Composición)
        self.universidad = universidad
        self.carrera = carrera

    def imprimir_informacion(self):
        """
        Imprime la especialidad, edad, nombre y universidad del estudiante.
        """
        print("--- Información del Estudiante ---")
        print(f"Nombre del Estudiante: {self.nombre}")
        print(f"Edad: {self.edad} años")
        # Accedemos a los datos de los objetos anidados
        print(f"Universidad: {self.universidad.obtener_nombre()}")
        print(f"Especialidad: {self.carrera.obtener_especialidad()}")


# --- Bloque Principal de Ejecución ---

# 1. Crear las instancias de las clases de apoyo
#    a. Crear el objeto Universidad
mi_universidad = Universidad("Universidad Nacional de Córdoba")
#    b. Crear el objeto Carrera
mi_carrera = Carrera("Licenciatura en Ciencias de la Computación")

# 2. Crear el objeto principal "persona" (Instancia de Estudiante)
#    Le pasamos la información básica y los objetos de las otras clases
persona = Estudiante(
    nombre="Sofía Pérez",
    edad=21,
    universidad=mi_universidad,  # Pasamos el objeto mi_universidad
    carrera=mi_carrera           # Pasamos el objeto mi_carrera
)

# 3. Imprimir toda la información usando el objeto persona
persona.imprimir_informacion()