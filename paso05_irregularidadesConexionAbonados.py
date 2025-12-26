import time, pyautogui
from tratamiento_datosImagenes import obtener_capturarPantalla
from paso10_sms_telegram import sms_telegram, sms_telegram_notificacionFallaServicios
from paso01_vaciarContenido import vaciar_carpetas
from paso02_tratamientoBaseDatos import update_registrosAbonados
from paso03_gestionProcesosAplicativo import cerrarProceso_babyware
from paso06_buscarVentana import buscarVentanaActiva, cerrarVentanaActiva
from paso07_notificacion_ticket_email import enviar_correo


def validacion_alertaAlarmaActiva(abonado, codigo):
    time.sleep(1)
    ventanaAlarma = buscarVentanaActiva("Alarma")
    if ventanaAlarma == True:
        print(f"🚨  ACTIVACION DE ALARMA: {abonado}")
        time.sleep(1)
        rutaImagen_alarmaActiva = obtener_capturarPantalla(abonado, codigo, "fallas_alarmas")
        time.sleep(1)
        sms_telegram(abonado, codigo, None, "fallas_alarmas", rutaImagen_alarmaActiva, None, None)
        time.sleep(1)
        enviar_correo("email_alertaAlarma", codigo, None, abonado, None, "fallas_alarmas")
        time.sleep(1)
        vaciar_carpetas(["fallas_alarmas"])
        time.sleep(2)
        cerrarVentanaActiva("Alarma")
        time.sleep(2)
    else:
        print("✅  No se encontro ACTIVACION DE ALARMA")
        pass
    

def reiniciarAplicativo(abonado, codigo, e):
        time.sleep(1)
        if e is not None:
            time.sleep(2)
            update_registrosAbonados(abonado, codigo, None, "error")
            time.sleep(1)
            rutaImagen_e = obtener_capturarPantalla(abonado, codigo, "e")
            time.sleep(1)
            sms_telegram_notificacionFallaServicios(abonado, codigo, rutaImagen_e, e)
            time.sleep(2)
            pass
        cerrarProceso_babyware()
        time.sleep(2)