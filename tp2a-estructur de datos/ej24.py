# Ejercicio 24: Agenda de tareas
agenda = {}

while True:
    dia = input("Dime el día de la semana (o 'salir' para terminar): ").lower()
    if dia == 'salir':
        break
    if dia in agenda:
        print(f"Tienes {len(agenda[dia])} tareas pendientes para el {dia}:")
        for i, tarea in enumerate(agenda[dia]):
            print(f"- {i+1}. {tarea}")
    else:
        print(f"Tienes 0 tareas pendientes para el {dia}.")

    anotar = input("¿Qué anotamos? (o 'no' para continuar al siguiente día): ").lower()
    if anotar != 'no':
        if dia not in agenda:
            agenda[dia] = []
        agenda[dia].append(anotar)

print("\nAgenda final:")
for dia, tareas in agenda.items():
    print(f"{dia.capitalize()}: {tareas}")

print("-" * 30)