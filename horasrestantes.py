from datetime import datetime 

proximo_turno = datetime(2026, 2,22,6, 0)

#hora exacta actual
ahora = datetime.now()

#calculando la diferencia 
tiempo_restante = proximo_turno - ahora

# Horas libres
segundos_totales = int(tiempo_restante.total_seconds())
horas = segundos_totales // 3600
minutos = (segundos_totales % 3600) // 60

print(f"--MONITOR DESCANSO--")
print(f"Faltan {horas} horas y {minutos} minutos para tu turno de 6 am")

if horas > 8:
    print(f"Aun tienes tiempo para estudiar o relajarte")
else:
    print("Prioriza tu descanso estas a pocas horas de entrar a trabajar")
