import os, time, subprocess, schedule 


def lanzar_crontab_robot():
    print("\n🤖🚀 ¡INICIANDO ROBOT! PREPARANDO SISTEMA... 🚀🤖\n")
    folder_actual = os.path.dirname(os.path.abspath(__file__))
    archivo_a_ejecutar = os.path.join(folder_actual, "main.py")
    subprocess.run(["python", archivo_a_ejecutar])


def horario_robot():
    """ horarios de produccion """
    schedule.every().day.at("04:20").do(lanzar_crontab_robot)
    schedule.every().day.at("12:30").do(lanzar_crontab_robot)
    #schedule.every().day.at("19:20").do(lanzar_crontab_robot)
    while True:
        schedule.run_pending()
        time.sleep(1)


horario_robot()