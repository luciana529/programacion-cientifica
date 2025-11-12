# Ejercicio 25: Extraer promedio de notas de una cadena de texto
cadena_notas = '7.8,6,4.5,9.8#Ana;;2.3,3.4,4.5,2.1#Miguel;;'
registros = [registro.strip() for registro in cadena_notas.strip(';').split(';;')]
notas_promedio = {}

for registro in registros:
    partes = registro.split('#')
    if len(partes) == 2:
        notas_str = partes[0].split(',')
        nombre = partes[1]
        try:
            notas = [float(nota) for nota in notas_str]
            promedio = sum(notas) / len(notas) if notas else 0
            notas_promedio[nombre] = promedio
        except ValueError:
            print(f"Error al convertir notas para {nombre}")

print(f"Diccionario de nombres y promedios: {notas_promedio}")

print("-" * 30)