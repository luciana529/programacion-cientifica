# Programa para verificar si un número entero positivo es múltiplo de 5

def verificar_multiplo_de_5():
    while True:
        try:
            numero = int(input("Ingrese un entero positivo: "))
            if numero <= 0:
                print("Por favor, ingrese un número positivo.")
            else:
                break
        except ValueError:
            print("Entrada inválida. Por favor, ingrese un número entero.")

    if numero % 5 == 0:
        print(f"El número {numero} es múltiplo de 5.")
    else:
        print(f"El número {numero} no es múltiplo de 5.")

# Llamar a la función para ejecutar el programa
verificar_multiplo_de_5()