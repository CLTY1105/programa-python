def calcular_jornada(recurso):
    total = 0
    for i in range(1, 6):
        total = total + recurso[i]
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"
    print("Nombre:", recurso[0])
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print()


equipo = [
    ["Ana", 8, 9, 8, 10, 9],
    ["Carlos", 8, 8, 8, 8, 8],
    ["Laura", 7, 8, 6, 8, 7],
    ["Pedro", 10, 9, 10, 9, 8]
]

print("Reporte de horas semanales")
print()

for i in range(4):
    calcular_jornada(equipo[i])
