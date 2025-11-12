class Cliente:
    """Clase que representa a un cliente con nombre y saldo (cantidad)."""
    
    def __init__(self, nombre, cantidad=0):
        """Inicializa el cliente con nombre y saldo."""
        self.nombre = nombre
        self.cantidad = cantidad

    # --- Métodos de la clase Cliente ---
    
    def depositar(self, monto):
        """Añade el monto al saldo del cliente."""
        # Se asegura que el monto sea positivo
        if monto > 0:
            self.cantidad += monto
            print(f"-> {self.nombre} ha depositado {monto:.2f}. Nuevo saldo: {self.cantidad:.2f}")
            return monto # Devolvemos el monto para que el Banco lo pueda sumar al total
        return 0 # Si el monto no es válido, devuelve 0

    def extraer(self, monto):
        """Resta el monto del saldo, si es posible."""
        if monto > 0:
            if self.cantidad < monto:
                print(f"-> {self.nombre} no tiene saldo ({self.cantidad:.2f}) suficiente para extraer {monto:.2f}")
                return 0
            else:
                self.cantidad -= monto
                print(f"-> {self.nombre} ha extraído {monto:.2f}. Nuevo saldo: {self.cantidad:.2f}")
                return monto # Opcional: devolver el monto extraído
        return 0

    def mostrar_total(self):
        """Imprime el saldo actual del cliente."""
        print(f"Saldo actual de {self.nombre}: {self.cantidad:.2f}")
        
    def __str__(self):
        """Método especial para representación en cadena del objeto."""
        return f"Cliente: {self.nombre}, Saldo: {self.cantidad:.2f}"


class Banco:
    """Clase que administra a los clientes y calcula el total depositado."""
    
    def __init__(self, cliente1, cliente2, cliente3):
        """Inicializa el banco con una lista de 3 clientes."""
        self.clientes = [cliente1, cliente2, cliente3]
        # Atributo para llevar la cuenta total de los depósitos del día
        self.total_depositos_dia = 0.0

    def operar(self, monto_deposito, monto_extraccion):
        """Realiza operaciones con los clientes y acumula el total depositado."""
        print("\n--- INICIANDO OPERACIONES ---")
        
        # Operar con el cliente 1
        print(f"\nOperación con {self.clientes[0].nombre}:")
        self.total_depositos_dia += self.clientes[0].depositar(monto_deposito)
        self.clientes[0].extraer(monto_extraccion)
        
        # Operar con el cliente 2
        print(f"\nOperación con {self.clientes[1].nombre}:")
        self.total_depositos_dia += self.clientes[1].depositar(monto_deposito)
        self.clientes[1].extraer(monto_extraccion * 2) # Extrae el doble
        
        # Operar con el cliente 3
        print(f"\nOperación con {self.clientes[2].nombre}:")
        self.total_depositos_dia += self.clientes[2].depositar(monto_deposito)
        self.clientes[2].extraer(monto_extraccion)


    def mostrar_saldos(self):
        """Muestra el saldo final de cada cliente."""
        print("\n--- SALDOS INDIVIDUALES ---")
        for cliente in self.clientes:
            cliente.mostrar_total()

    def deposito_total(self):
        """Imprime el total acumulado en depósitos del día."""
        print("\n--- REPORTE DEL BANCO ---")
        print(f"Cantidad total depositada hoy: {self.total_depositos_dia:.2f}")

# --- Bloque Principal de Ejecución ---

# 1. Crear las instancias de los clientes
cliente1 = Cliente("JUAN", 1000)
cliente2 = Cliente("ANA", 500)
cliente3 = Cliente("PEDRO", 2000)

# 2. Obtener los montos de operación
try:
    monto_deposito = float(input("\nIngrese el monto a depositar para cada cliente: "))
    monto_extraccion = float(input("Ingrese el monto a extraer para algunos clientes: "))
except ValueError:
    print("Error: Por favor, ingrese valores numéricos.")
    exit()

# 3. Crear el banco con los clientes
banco = Banco(cliente1, cliente2, cliente3)

# 4. Realizar las operaciones
banco.operar(monto_deposito, monto_extraccion)

# 5. Mostrar saldos y el total depositado
banco.mostrar_saldos()
banco.deposito_total()