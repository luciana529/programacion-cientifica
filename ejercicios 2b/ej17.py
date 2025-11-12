def bucle_infinito():
   
    print("--- Inicio del Bucle Infinito ---")
    print("Este programa se ejecutará indefinidamente hasta que lo detengas manualmente.")
    print("Para detenerlo, presiona Ctrl+C en la terminal donde se está ejecutando.")

    contador = 0
    while True: # 'True' siempre es verdadero, por lo que la condición nunca se vuelve falsa
        print(f"Iteración número: {contador}")
        contador += 1

bucle_infinito()