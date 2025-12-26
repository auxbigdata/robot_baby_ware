import pygetwindow as gw
import time


def buscarVentanaActiva(nombre_ventana):
    ventanas = gw.getAllTitles()  
    for tituloVentana in ventanas:
        if tituloVentana.startswith(nombre_ventana):  
            ventana = gw.getWindowsWithTitle(tituloVentana)[0]
            ventana.activate()
            ventana.restore()
            print(f"\n✅  Ventana: {nombre_ventana} Activa ")
            time.sleep(2)
            return True
    print(f"❌  No hay ventana:  {nombre_ventana} Activa")
    return False


def cerrarVentanaActiva(nombre_ventana):
    ventana = gw.getWindowsWithTitle(nombre_ventana)
    if ventana:
        ventana[0].close()
        print(f"\n✅  Ventana: {nombre_ventana} Cerrada ")
    else:
        print(f"❌  No hay ventana:  {nombre_ventana} por Cerrar")