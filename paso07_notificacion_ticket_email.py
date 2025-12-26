import requests, os, smtplib, time
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from config import CORREO_SERVICE_DESK, CORREO_DESTINATARIO_AREA_SEGURIDAD, PASSWORD_CORREO_REMITENTE_AREA_DESARROLLO, CORREO_REMITENTE_AREA_DESARROLLO, fechaHora
from tratamiento_datosImagenes import obtener_todasRutasImagenes
from paso01_vaciarContenido import vaciar_carpetas

SALTO_LINEA = "\n" * 3

def validar_contenidoCarpeta_fallasConexionAbonados():
    ruta_actual = os.getcwd()
    carpeta_imagenes = os.path.join(ruta_actual, "fallas_conexion")
    if os.listdir(carpeta_imagenes):
        time.sleep(2)
        print("✅  Hay fallas de conexion abonados")
        time.sleep(2)
        print("✅  Enviando mail con fallas conexion abonados")
        enviar_correo("email_fallasConexion", None, None, None, None, "fallas_conexion")
        time.sleep(3)
    else:
        time.sleep(1)
        print("✅  No hay fallas de conexion abonados")


def crear_ticket_servidesk(codigo:int, abonado:str, tipo_ticket:str)->int:
    url = "http://10.1.1.4:8094/servicedesk_api_rest/v1"  
    
    if tipo_ticket == "ticket_abonadoNoEncontrado":
        observaciones = "<h1>FAVOR CREAR ABONADO ("+abonado+") DEL ROBOT Y EN SGC EL PDV CODIGO #"+codigo+"</h1><br><h1>1. Se Solicita creacion de abonado en el dispositivo donde se ejecuta la automatizacion en el area de T.I.</h1><br><span style='color: red;'> Recordar que al no realizar el proceso de creacion lo antes posible truncara la obtencion de bateria y actualizacion de hora en el abonado</span>"
    elif tipo_ticket == "ticket_fallaNumSerie":
        observaciones = "<h1>NOVEDAD REGISTRADA EN ABONADO: ("+abonado+") CON CODIGO PDV #"+codigo+"</h1><br><h1>Nota. Se registro la siguiente novedad en el abonado " + abonado +" donde se ejecuta la automatizacion en el area de T.I.</h1><br><span style='color: red;'> Recordar que al no realizar el proceso en el tiempo establecido afectara la obtencion de bateria y actualizacion de hora en el abonado</span>"
    datos = {
        "con": "1",
        "tipo_solicitante": "2",
        "solicitante": "Aseguridad",
        "observaciones": observaciones,
        "plantilla": "158083000005754451"
    }
    files = []
    response = requests.request("POST", url, data=datos, files=files)
    if response.status_code == 200:
        print("Datos enviados exitosamente a la API.")
        response_json = response.json()
        ticket_display_id = response_json["request"]["id_ticket"]
        id_ticket = response_json["request"]["ticket_display"]
        return id_ticket, ticket_display_id
    else:
        print(f"Error al enviar datos a la API. Código de estado: {response.status_code}")


def enviar_correo(tipo, codigo, estado, abonado, id_ticket, carpeta):
    try:
        remitente = CORREO_REMITENTE_AREA_DESARROLLO
        contraseña_remitente = PASSWORD_CORREO_REMITENTE_AREA_DESARROLLO
        destinatario1 = CORREO_SERVICE_DESK
        destinatario2 = CORREO_DESTINATARIO_AREA_SEGURIDAD
        message = MIMEMultipart()
        message["From"] = remitente

        if tipo == "email_AbonadoNoEncontrado":
            destinatarios = [destinatario2, destinatario1]
            subject = f"##{id_ticket}## PDV no encontrados o registrados en BabyWare: " + fechaHora()
            cuerpo = (
                f"Estimados responsables,\n\nMe dirijo a ustedes para informar sobre el punto de Venta (PDV) que no se encontró en el testing de BabyWare, por ende no estan registrados, y se requieren registrar en el aplicativo BabyWare\n\nPara ello, se proporciona la siguiente información detallada:\n\n1. Código: {codigo}\n2. Estado: {estado}\n3. Abonado: {abonado}\n\nFAVOR, SE REQUIERE REGISTRAR LOS SIGUIENTES PUNTOS DE VENTA EN EL APLICATIVO DE BABYWARE EN EL DISPOSITIVO DONDE SE ESTA EJECUTANDO LA AUTOMATIZACION"
                + SALTO_LINEA + "Agradezco la pronta respuesta al requerimiento."
            )
        elif tipo == "email_numSerie":
            destinatarios = [destinatario2, destinatario1]
            subject = f"##{id_ticket}## PDV Numero de Serie No coincide: " + fechaHora()
            cuerpo = (
                f"Estimados responsables,\n\nMe dirijo a ustedes para informar sobre el punto de Venta (PDV) que su numero de serie no coincide, en el aplicativo BabyWare\n\nPara ello, se proporciona la siguiente información detallada:\n\n1. Código: {codigo}\n2. Estado: {estado}\n3. Abonado: {abonado}\n\nFAVOR, SE SOLICITA QUE PERSONAL DE SEGURIDAD QUE ATIENDA LA NOVEDAD."
                + SALTO_LINEA + "Agradezco la pronta respuesta al requerimiento."
            )
        elif tipo == "email_fallasConexion":
            destinatarios = [destinatario2]
            subject = "Errores en Conexion alarmas PDV. testing " + fechaHora()
            cuerpo = (
            "Estimados responsables,\n\nMe dirijo a ustedes para informar sobre las deficiencias detectadas en la conexión de alarmas en nuestros Puntos de Venta (PDV).\n\nPara ello, se proporciona la siguiente información detallada:\n\n1. Nombre del Punto de Venta afectado.\n2. Fecha y hora exacta del testeo realizado.\n3. Captura y adjunto de la fotografía que muestra el error de conexión al punto de venta."
            + SALTO_LINEA
            )
        elif tipo == "email_alertaAlarma":
            destinatarios = [destinatario2]
            subject = "Alerta Activacion de Alarma de PDV: " + fechaHora()
            cuerpo = (
            "Estimados responsables,\n\nMe dirijo a ustedes para informar sobre algunos puntos de Venta (PDV) que al conectarse notifican Activacion de la Alerta de la Alarma.\n\nPara ello, se proporciona la siguiente información detallada:\n\n1. Nombre del Punto de Venta Con la activacion.\n2. Fecha y hora exacta del testeo realizado.\n3. Captura y adjunto de la fotografía que muestra la activacion de la alarma de punto de venta."
            + SALTO_LINEA + "Agradezco la pronta respuesta al requerimiento."
            )
        message["To"] = ", ".join(destinatarios)
        message["Subject"] = subject
        message.attach(MIMEText(cuerpo, "plain"))

        if tipo == "email_numSerie" or tipo == "email_fallasConexion" or tipo == "email_alertaAlarma":
            listaImagenes = obtener_todasRutasImagenes(carpeta)
            contador = 1
            for nombre_imagen, ruta_imagen in listaImagenes:
                with open(ruta_imagen, "rb") as imagen_file:
                    imagen_adjunta = MIMEImage(imagen_file.read())
                    imagen_adjunta.add_header("Content-ID", f"<{nombre_imagen}>")
                    message.attach(imagen_adjunta)
                    cuerpo_nombre_imagen = (
                        f"\n<p><strong>{contador}. Punto de Venta:  {nombre_imagen}</p>"
                    )
                    message.attach(MIMEText(cuerpo_nombre_imagen, "html"))
                    cuerpo_imagen = f'<img src="cid:{nombre_imagen}" alt="{nombre_imagen}">'
                    message.attach(MIMEText(cuerpo_imagen, "html"))
                    contador += 1
        server = smtplib.SMTP("10.1.1.1", 587)
        server.starttls()
        server.login(remitente, contraseña_remitente)
        server.send_message(message)
        server.quit()
        print(f"✅ Correo enviado: ({subject})")
        time.sleep(2)
        vaciar_carpetas([carpeta])
        time.sleep(1)
    except Exception as e:
        print("❌ Error al enviar e-mail:", e)        
