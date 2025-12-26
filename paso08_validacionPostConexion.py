import time, pyautogui
from tratamiento_datosImagenes import obtenerRutaImagenes, obtenerCoordenadas_ImagenPantalla, obtener_capturarPantalla
from paso05_irregularidadesConexionAbonados import validacion_alertaAlarmaActiva, reiniciarAplicativo
from paso02_tratamientoBaseDatos import update_registrosAbonados
from paso04_actualizacionAbonado import actualizar_fechaAbonado, capturar_bateriaAbonado
from paso07_notificacion_ticket_email import crear_ticket_servidesk, enviar_correo
from paso10_sms_telegram import sms_telegram
from paso06_buscarVentana import buscarVentanaActiva


def guardar_cambios():
    rutaImagen_guardarCambios = obtenerRutaImagenes("img_guardar.png")
    coordenadaImagen_guardarCambios = obtenerCoordenadas_ImagenPantalla(rutaImagen_guardarCambios)
    time.sleep(1)
    pyautogui.move(coordenadaImagen_guardarCambios)
    time.sleep(1)
    pyautogui.click(coordenadaImagen_guardarCambios)
    time.sleep(1)


def POST_conexionAbonado(abonado, codigo):
    try:
        time.sleep(3)
        validacion_alertaAlarmaActiva(abonado, codigo)
        time.sleep(1)
        rutaImagen_EsperarTareas = obtenerRutaImagenes("msj_errores_perdida_conexion_central.png")
        tiempo = 0
        while tiempo <= 35:
            print(f"\n⚠️  ESPERA DE 35 SEGUNDOS.\n")
            time.sleep(1)
            coordendasImagen_EsperarTareas = obtenerCoordenadas_ImagenPantalla(rutaImagen_EsperarTareas)
            if coordendasImagen_EsperarTareas != "error":
                time.sleep(2)
                print("\n🛑 ¡La imagen de falla de conexion ha aparecido, validar...")
                time.sleep(2)
                rutaImagen_errorPostConexion = obtener_capturarPantalla(abonado, codigo, "fallas_conexion")
                time.sleep(1)
                sms_telegram(abonado, codigo, None, "sms_fallaConexionAbonado", rutaImagen_errorPostConexion, None, None)
                time.sleep(1)
                update_registrosAbonados(abonado, codigo, None, "error")
                time.sleep(1)
                reiniciarAplicativo(abonado, codigo, e)
                time.sleep(1)
                return
            else:
                time.sleep(1)
                tiempo += 1
                print(f"⌛️  Time: {tiempo}")
        print(f"\n✅  FINALIZANDO ESPERA DE 35 SEGUNDOS\n")
        time.sleep(1)
        actualizar_fechaAbonado(abonado, codigo)
        time.sleep(1)
        bateria = capturar_bateriaAbonado()
        time.sleep(1)
        guardar_cambios()
        time.sleep(1)
        update_registrosAbonados(abonado, codigo, bateria, "exito")
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, None)
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e)
        time.sleep(1)

""" FUNCION DE VALIDACION CONEXION DE ABONADO - ERROR NO VALIDADO """
def validacionConexionAbonado_errorNoValidado(abonado, codigo):
    try:
        time.sleep(1)
        rutaCapturaImagen_errorSistema = obtener_capturarPantalla(abonado, codigo, "fallas_conexion")
        time.sleep(2)
        sms_telegram(abonado, codigo, None, "sms_fallaConexionAbonado", rutaCapturaImagen_errorSistema, None, None)
        time.sleep(1)
        update_registrosAbonados(abonado, codigo, None, "error")
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, None)
        time.sleep(2)
    except Exception as e:
        time.sleep(2)
        reiniciarAplicativo(abonado, codigo, e)

""" FUNCION DE VALIDACION CONEXION DE ABONADO CON MENSAJE DE CAMBIOS EN LA CENTRAL """
def validacionConexionAbonado_cambiosCentral(abonado, codigo):
    try:   
        time.sleep(1)
        print("🔍  Conexion Completa: cambios en la central")
        time.sleep(2)
        rutaImagen = obtenerRutaImagenes("msj_no_leer_cambios.png")
        coordenadas = obtenerCoordenadas_ImagenPantalla(rutaImagen)
        time.sleep(1)
        pyautogui.moveTo(coordenadas)
        time.sleep(1)
        pyautogui.click(coordenadas)
        time.sleep(2)
        pyautogui.press("tab")
        time.sleep(1)
        pyautogui.press("enter")
        time.sleep(4)
        validacion_alertaAlarmaActiva(abonado, codigo)
        time.sleep(1)
        rutaImagen1 = obtenerRutaImagenes("msj_progreso_sistema.png")
        coordenadaImagen1 = obtenerCoordenadas_ImagenPantalla(rutaImagen1)
        time.sleep(1)
        pyautogui.moveTo(coordenadaImagen1)
        time.sleep(1)
        pyautogui.click(coordenadaImagen1)
        time.sleep(1)
        rutaImagen3 = obtenerRutaImagenes("chulo.png")
        coordenadaImagen3 = obtenerCoordenadas_ImagenPantalla(rutaImagen3)
        time.sleep(2)
        pyautogui.moveTo(coordenadaImagen3)
        time.sleep(1)
        pyautogui.click(coordenadaImagen3)
        time.sleep(2)
        pyautogui.press("tab")
        time.sleep(2)
        pyautogui.press("enter")
        time.sleep(3)
        validacion_alertaAlarmaActiva(abonado, codigo)
        time.sleep(2)
        pyautogui.hotkey("win", "up")
        time.sleep(1)
        POST_conexionAbonado(abonado, codigo)
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e) 

""" FUNCION DE VALIDACION CONEXION DE ABONADO CUANDO LAS TAREAS SON INCOMPLETADAS """
def validacionConexionAbonado_tareasIncompletas(abonado, codigo):
    try:
        time.sleep(1)
        print("🔍  Conexion Incompleta")
        time.sleep(1)
        rutaImagen_tareasIncompletas = obtenerRutaImagenes("msj_no_se_puede_completar_tarea.png")
        coordenadaImagen_tareasIncompletas = obtenerCoordenadas_ImagenPantalla(rutaImagen_tareasIncompletas)
        time.sleep(1)
        pyautogui.move(coordenadaImagen_tareasIncompletas)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_tareasIncompletas)
        time.sleep(1)
        rutaCapturaImagen_tareasIncompletas = obtener_capturarPantalla(abonado, codigo, "fallas_conexion")
        time.sleep(1)
        sms_telegram(abonado, codigo, None, "sms_fallaConexionAbonado", rutaCapturaImagen_tareasIncompletas, None, None)
        time.sleep(1)
        update_registrosAbonados(abonado, codigo, None, "error")
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, None) 
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e)

""" FUNCION DE VALIDACION CONEXION DE ABONADO CUANDO LAS TAREAS SON COMPLETADAS CORRECTAMENTE """
def validacionConexionAbonado_tareasCompletadas(abonado, codigo):
    try:   
        time.sleep(1)
        print("🔍  Conexion Completa")
        time.sleep(1)
        rutaImagen_progresoSistema = obtenerRutaImagenes("msj_progreso_sistema.png")
        coordenadaImagen_progresoSistema = obtenerCoordenadas_ImagenPantalla(rutaImagen_progresoSistema)
        time.sleep(1)
        pyautogui.moveTo(coordenadaImagen_progresoSistema)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_progresoSistema)
        time.sleep(2)
        rutaImagen_chulos = obtenerRutaImagenes("chulo.png")
        coordenadaImagen_chulos = obtenerCoordenadas_ImagenPantalla(rutaImagen_chulos)
        time.sleep(1)
        pyautogui.moveTo(coordenadaImagen_chulos)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_chulos)
        time.sleep(1)
        pyautogui.press("tab")
        time.sleep(1)
        pyautogui.press("enter")
        time.sleep(5)
        validacion_alertaAlarmaActiva(abonado, codigo)
        time.sleep(1)
        pyautogui.hotkey("win", "up")
        time.sleep(1)
        POST_conexionAbonado(abonado, codigo)
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e) 
        
""" FUNCION DE VALIDACION CONEXION DE ABONADO CUANDO SURGE LA NOVEDAD DE NUMERO DE SERIE NO COINCIDE """
def validacionConexionAbonado_serie_nocoincide(abonado, codigo, estado):
    try:
        time.sleep(1)
        print("🔍  Conexion Incompleta: Numero Serie no Coincide")
        time.sleep(1)
        rutaImagen_numeroSerieNoCoincide = obtenerRutaImagenes("msj_num_serie_no_coincide.png")
        coordenadaImagen_numeroSerieNoCoincide = obtenerCoordenadas_ImagenPantalla(rutaImagen_numeroSerieNoCoincide)
        time.sleep(1)
        pyautogui.move(coordenadaImagen_numeroSerieNoCoincide)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_numeroSerieNoCoincide)
        time.sleep(1)
        rutaCapturaImagen_numeroSerieNoCoincide = obtener_capturarPantalla(abonado, codigo, "fallas_num_serie")
        time.sleep(3)
        print(f"\n⚙️  Generando Ticket Service Desk")
        id_ticket, ticket_display_id = crear_ticket_servidesk(codigo, abonado, "ticket_fallaNumSerie")
        time.sleep(2)
        sms_telegram(abonado, codigo, id_ticket, "sms_fallaNumeroSerie", rutaCapturaImagen_numeroSerieNoCoincide, ticket_display_id, None)
        time.sleep(2)
        enviar_correo("email_numSerie", codigo, estado, abonado, id_ticket, "fallas_num_serie")
        time.sleep(1)
        update_registrosAbonados(abonado, codigo, None, "fecha_sys")
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, None) 
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e) 
        
""" FUNCION DE VALIDACION CONEXION DE ABONADO CUANDO SURGE LA NOVEDAD DE ERRORES EN EL SISTEMA """
def validacionConexionAbonado_erroresSistema(abonado, codigo):
    try:
        time.sleep(1)
        print("🔍  Conexion Incompleta: Errores sistema")
        time.sleep(2)
        rutaImagen_errorSistema = obtenerRutaImagenes("msj_los_sigueintes_errores_ocurrieron_en_el_sistema.png")
        coordenadaImagen_errorSistema = obtenerCoordenadas_ImagenPantalla(rutaImagen_errorSistema)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_errorSistema)
        time.sleep(1)
        rutaCapturaImagen_errorSistema = obtener_capturarPantalla(abonado, codigo, "fallas_conexion")
        time.sleep(2)
        sms_telegram(abonado, codigo, None, "sms_fallaConexionAbonado", rutaCapturaImagen_errorSistema, None, None)
        time.sleep(1)
        update_registrosAbonados(abonado, codigo, None, "error")
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, None)
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e)

""" FUNCION DE VALIDACION CONEXION DE ABONADO CUANDO SURGE LA NOVEDAD PERDIDA DE CEONXION CON LA CENTRAL """ 
def validacionConexionAbonado_perdidaConexionCentral(abonado, codigo):  
    try: 
        time.sleep(1)
        print("🔍  Conexion Incompleta: perdida conexion Central")
        time.sleep(1)
        rutaImagen_perdidaConexionCentral = obtenerRutaImagenes("msj_errores_perdida_conexion_central.png")
        coordenadaImagen_perdidaConexionCentral = obtenerCoordenadas_ImagenPantalla(rutaImagen_perdidaConexionCentral)
        time.sleep(1)
        buscarVentanaActiva("Notificación del sistema")
        time.sleep(2)
        pyautogui.move(coordenadaImagen_perdidaConexionCentral)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_perdidaConexionCentral)
        time.sleep(1)
        rutaCapturaImagen_perdidaConexioCentral = obtener_capturarPantalla(abonado, codigo, "fallas_conexion")
        time.sleep(1)
        sms_telegram(abonado, codigo, None, "sms_fallaConexionAbonado", rutaCapturaImagen_perdidaConexioCentral, None, None)
        time.sleep(1)
        update_registrosAbonados(abonado, codigo, None, "error")
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, None) 
        time.sleep(1)
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e)