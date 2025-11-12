# Ejercicio 23: Diccionario de alumnos y notas
def obtener_notas_alumnos():
    """Pide al usuario la lista de alumnos y sus notas, creando un diccionario."""
    alumnos_str = input("Ingrese la lista de alumnos separados por ';': ")
    alumnos = [alumno.strip() for alumno in alumnos_str.split(';')]
    notas = {}
    for alumno in alumnos:
        while True:
            try:
                nota_str = input(f"Ingrese la nota de {alumno}: ")
                nota = float(nota_str)
                notas[alumno] = nota
                break
            except ValueError:
                print("Por favor, ingrese un número válido para la nota.")
    return notas

notas_alumnos = obtener_notas_alumnos()

def consultar_nota(diccionario_notas):
    """Pregunta al usuario por un alumno y muestra su nota."""
    alumno_consultar = input("Ingrese el nombre del alumno para consultar su nota: ")
    if alumno_consultar in diccionario_notas:
        print(f"La nota de {alumno_consultar} es: {diccionario_notas[alumno_consultar]}")
    else:
        print(f"No se encontró al alumno '{alumno_consultar}' en el diccionario.")

consultar_nota(notas_alumnos)

print("-" * 30)