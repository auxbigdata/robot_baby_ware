import time, pyautogui
from paso10_sms_telegram import sms_telegram
from paso02_tratamientoBaseDatos import Consultar_ListaAbonados
from paso01_vaciarContenido import limpiar_pythonCache, vaciar_carpetas
from paso03_gestionProcesosAplicativo import abrirProceso_babyware, cerrarProceso_babyware
from paso05_irregularidadesConexionAbonados import validacion_alertaAlarmaActiva
from paso08_validacionPostConexion import validacionConexionAbonado_errorNoValidado, validacionConexionAbonado_perdidaConexionCentral, validacionConexionAbonado_erroresSistema, validacionConexionAbonado_tareasCompletadas, validacionConexionAbonado_tareasIncompletas, validacionConexionAbonado_cambiosCentral, validacionConexionAbonado_serie_nocoincide
from paso07_notificacion_ticket_email import crear_ticket_servidesk, enviar_correo, validar_contenidoCarpeta_fallasConexionAbonados
from tratamiento_datosImagenes import obtenerCoordenadas_ImagenPantalla, obtenerRutaImagenes


sms_telegram(None, None, None,"ejecutando", None, None, None)
time.sleep(2)
cerrarProceso_babyware()
time.sleep(1)
limpiar_pythonCache()
time.sleep(2)
listadoAbonados = Consultar_ListaAbonados()
time.sleep(1)
sms_telegram(None, None, None,"listadoAbonados", None, None, listadoAbonados)
time.sleep(1)
vaciar_carpetas(["fallas_conexion", "fallas_alarmas", "fallas_num_serie", "bateria", "e"])
time.sleep(1)
if not listadoAbonados:
    sms_telegram(None, None, None,"cero_abonados", None, None, None)
    time.sleep(1)
else:
    for abonado_info in listadoAbonados:
        codigo, abonado, estado = abonado_info
        
        time.sleep(1)
        abrirProceso_babyware()

        time.sleep(5)
        rutaImagen_abonadosMenu = obtenerRutaImagenes("abonados_menu.png")
        coordenadaImagen_abonandosMenu = obtenerCoordenadas_ImagenPantalla(rutaImagen_abonadosMenu)
        time.sleep(1)
        pyautogui.click(coordenadaImagen_abonandosMenu)
        time.sleep(2)
        pyautogui.hotkey("win", "up")
        time.sleep(2)
        if estado == "ENCONTRADO":
            time.sleep(1)
            rutaImagen_lupa = obtenerRutaImagenes("lupa.png")
            coordenadaImagen_lupa = obtenerCoordenadas_ImagenPantalla(rutaImagen_lupa)
            time.sleep(1)
            pyautogui.doubleClick(coordenadaImagen_lupa)
            time.sleep(3)
            print(f"\n📌  Buscando Abonado: #" + codigo + "Abonado: " + abonado)
            time.sleep(1)
            pyautogui.typewrite(codigo, interval=0.4)
            
            time.sleep(2)
            pyautogui.press("enter")

            time.sleep(3)
            rutaImagen_conectarAbonado = obtenerRutaImagenes("conectar.png")
            coordenadaImagen_conectarAbonado = obtenerCoordenadas_ImagenPantalla(rutaImagen_conectarAbonado)
            time.sleep(1)
            pyautogui.click(coordenadaImagen_conectarAbonado)
            print("\n📡  Conectando")
            time.sleep(1)
            rutaImagen_esperarTareas = obtenerRutaImagenes("msj_esperar_completar_tareas.png")
            tiempoEspera = 0
            while True:
                coordenadasImagen_esperarTareas = obtenerCoordenadas_ImagenPantalla(rutaImagen_esperarTareas)
                if coordenadasImagen_esperarTareas != "error":
                    print("\n🛑  Imagen completar tareas: visualizada")
                    while True:
                        time.sleep(1)
                        tiempoEspera += 1
                        print(f"⌛️  Tiempo: {tiempoEspera} seg")
                        coordenadasImagen_esperarTareas = obtenerCoordenadas_ImagenPantalla(rutaImagen_esperarTareas)
                        if coordenadasImagen_esperarTareas == "error":
                            print(f"✅  Imagen a Desaparecido.\n")
                            break
                    break
                time.sleep(1)
            time.sleep(5)
            validacion_alertaAlarmaActiva(abonado, codigo)
            time.sleep(1)
            print("⌛️  Espera de 30 seg")
            time.sleep(30)
            print("✅  Termino espera 30 seg")
            validacion_encontrada = False
            imagenPantalla_tipoConexionAbonado = ["msj_errores_perdida_conexion_central.png","msj_los_sigueintes_errores_ocurrieron_en_el_sistema.png", "msj_no_se_puede_completar_tarea.png", "msj_tareas_completas.png", "msj_se_detectaron_cambios_en_central.png", "msj_num_serie_no_coincide.png"]
            for img in imagenPantalla_tipoConexionAbonado:
                rutaImagen_tipoConexionAbonado = obtenerRutaImagenes(img) 
                coordenadas = obtenerCoordenadas_ImagenPantalla(rutaImagen_tipoConexionAbonado)
                time.sleep(2)
                if coordenadas != "error":
                    if img == "msj_errores_perdida_conexion_central.png":
                        validacionConexionAbonado_perdidaConexionCentral(abonado, codigo)
                        
                    elif img == "msj_los_sigueintes_errores_ocurrieron_en_el_sistema.png":
                        validacionConexionAbonado_erroresSistema(abonado, abonado)
                        
                    elif img == "msj_no_se_puede_completar_tarea.png":
                        validacionConexionAbonado_tareasIncompletas(abonado, codigo)
                        
                    elif img == "msj_tareas_completas.png":
                        validacionConexionAbonado_tareasCompletadas(abonado, codigo)
                        
                    elif img == "msj_se_detectaron_cambios_en_central.png":
                        validacionConexionAbonado_cambiosCentral(abonado, codigo)
                        
                    elif img == "msj_num_serie_no_coincide.png":
                        validacionConexionAbonado_serie_nocoincide(abonado, codigo, estado)
                    
                    time.sleep(1)
                    print("~validado con metodos anteriores: TRUE")   
                    validacion_encontrada = True
                    break

            if not validacion_encontrada:
                time.sleep(1)
                print("~ninguna de las validaciones anteriores funcionó: FALSE")
                time.sleep(1)
                validacionConexionAbonado_errorNoValidado(abonado, codigo)
                time.sleep(2)
        else:
            time.sleep(1)
            print(f"\n\n⚠️  Abonado No Encontrado:\n- pdv: {abonado}\n- Codigo: #{codigo}\n⚙️  GENERANDO TICKET SERVICE DESK")
            id_ticket, ticket_display_id  = crear_ticket_servidesk(codigo, abonado, "ticket_abonadoNoEncontrado")
            time.sleep(2)
            sms_telegram(abonado, codigo, id_ticket, "sms_abonadoNoEncontrado", None, ticket_display_id, None)
            time.sleep(2)
            enviar_correo("email_AbonadoNoEncontrado", codigo, estado, abonado, id_ticket, None)
            time.sleep(1)
            
time.sleep(1)
validar_contenidoCarpeta_fallasConexionAbonados()
time.sleep(1)
cerrarProceso_babyware()
time.sleep(1)
sms_telegram(None, None, None, "finalizado", None, None, None)
time.sleep(1)

#