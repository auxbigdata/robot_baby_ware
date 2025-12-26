import time


def msm_ejecutar_robot():
    start =""" 
                ⏳ cargando.
                ⏳ cargando..
                ⏳ cargando...\n
Iniciando Programa de Automatización de Procesos Babyware...

Nos complace anunciar el lanzamiento del Programa de Automatización de Procesos, una herramienta diseñada para ejecutar tareas
críticas de manera automatizada, optimizando la eficiencia y reduciendo los tiempos de operación. Este programa ha sido meticulosamente
desarrollado para llevar a cabo una serie de funciones vitales, incluyendo:

1. Gestión de Fecha y Hora.
2. Monitorización de Batería.
3. Reporte de Errores.

Horario --> 04:20 AM & 12:30 PM & 19:20 PM \n\n
"""
    for letras in start:
        print(letras, end="", flush=True)
        time.sleep(0.01)