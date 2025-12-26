import time, subprocess, pyautogui, psutil, time
from paso06_buscarVentana import buscarVentanaActiva


def abrirProceso_babyware():
    subprocess.Popen(["C:\Program Files (x86)\Paradox Security Systems\BabyWare\BabyWare.exe"])
    time.sleep(5)
    buscarVentanaActiva("BabyWare")
    time.sleep(2)
    pyautogui.write("1234", interval=0.3)
    time.sleep(3)
    pyautogui.press('enter')


def cerrarProceso_babyware():
    try:
        nombre_proceso = "BabyWare.exe"
        subprocess.run(["taskkill","/F","/IM", nombre_proceso], check=True)
        print(f"\n✅  Proceso {nombre_proceso} cerrado Satisfactoriamente.")
    except subprocess.CalledProcessError:
        print("✅  No hay proceso 'BabyWare' ejecutandose.")


def cerrarProceso_python():  
    for process in psutil.process_iter():
        try:
            cmdline = process.cmdline()
            if any("py" in arg for arg in cmdline) and "form.py" not in cmdline:
                process.kill()
                print(f"✅  Proceso cerrado Satisfactoriamente.")
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
        
