import telebot, time
from config import *

      
def sms_telegram_notificacionFallaServicios(abonado, codigo, ruta_imagen, e):
    bot = telebot.TeleBot(TOKEN_TELEGRAM_NOTIFICACION_FALLA_SERVICIOS)
    texto = (
    f"{fechaHora()}\n\n"
    f"<b>⛔️ ERROR DETECTADO EN CODIGO</b> ⛔️\n\n"
    f"🚫🚫<b>Abonado: </b>{abonado}🚫🚫\n"
    f"🚫🚫<b>Codigo PDV: </b>#{codigo}🚫🚫\n\n"
    f"<b>Descripcion error:</b>\n{e}\n"
    )
    with open(ruta_imagen, 'rb') as img_file:
        img_data = img_file.read()
        bot.send_photo(chat_id=CHAT_ID_NOTIFICACION_FALLA_SERVICIOS, photo=img_data, caption=texto, parse_mode="HTML")
    time.sleep(2)


def sms_telegram(abonado, codigo, id_ticket, tipo_novedad, ruta_imagen, ticket_display_id, listadoAbonados):
    bot = telebot.TeleBot(TOKEN_ROBOT_REPORTES_SEGURIDAD)
    texto = f"{fechaHora()}\n\n"
    if tipo_novedad == "sms_fallaNumeroSerie":
        texto += (
            f"📹 📌<b>DETALLE PDV:</b>📌 📹\n"
            f"<b>Ticket: </b>#{id_ticket}\n"
            f"<b>Abonado: </b>{abonado}\n"
            f"<b>Codigo PDV: </b>#{codigo}"
            f"\n\n✅ ✅ Ticket Generado <a href='https://sdpondemand.manageengine.com/app/itdesk/ui/requests/{ticket_display_id}/details'>#{ticket_display_id} - ticket visual #{id_ticket}</a> con exito !!✅ ✅"
        )
        with open(ruta_imagen, 'rb') as img_file:
            img_data = img_file.read()
            bot.send_photo(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, photo=img_data, caption=texto, parse_mode="HTML")
        time.sleep(2)
    elif tipo_novedad == "sms_fallaConexionAbonado":
        texto += (
            f"📹 📌<b>DETALLE PDV:</b>📌 📹\n"
            f"<b>Abonado: </b>{abonado}\n"
            f"<b>Codigo PDV: </b>#{codigo}"
        )
        with open(ruta_imagen, 'rb') as img_file:
            img_data = img_file.read()
            bot.send_photo(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, photo=img_data, caption=texto, parse_mode="HTML")
    elif tipo_novedad == "cero_abonados":
        texto = (
            f"⚠️  <b>info. Abonados</b>\n"
            f"<i>No hay registro de Abonados, favor revisar</i>\n\n"
            f"{fechaHora()}"
        )
        bot.send_message(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, text=texto, parse_mode="HTML")
    elif tipo_novedad == "sms_fallaNotificacionAlarmas":
        texto += (
            f"📹 📌<b>DETALLE PDV:</b>📌 📹\n"
            f"<b>Abonado: </b>{abonado}\n"
            f"<b>Codigo PDV: </b>#{codigo}"
        )
        with open(ruta_imagen, 'rb') as img_file:
            img_data = img_file.read()
            bot.send_photo(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, photo=img_data, caption=texto, parse_mode="HTML")
    elif tipo_novedad == "sms_abonadoNoEncontrado":
        texto += (
            f"<b>⛔️ ABONADO NO ENCONTRADO</b> ⛔️\n\n"
            f"<b>Abonado: </b>{abonado}\n"
            f"<b>Codigo PDV: </b>#{codigo}\n"
            f"<b>Ticket: </b>#{id_ticket}"
            f"\n\n✅ ✅ Ticket Generado <a href='https://sdpondemand.manageengine.com/app/itdesk/ui/requests/{ticket_display_id}/details'>#{ticket_display_id} - ticket visual #{id_ticket}</a> con exito !! ✅ ✅"
        )
        bot.send_message(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, text=texto, parse_mode="HTML")
    elif tipo_novedad == "ejecutando":
        texto = (
            f"<b>🚀 🤖 [ROBOT DE SEGURIDAD]</b>\n"
            f"<i>Iniciando ejecución de la automatización</i>\n\n"
            f"{fechaHora()}"
        )
        bot.send_message(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, text=texto, parse_mode="HTML")
    elif tipo_novedad == "finalizado":
        texto = (
            f"<b>✅ ✅ Ejecución del proceso automatizado finalizada con éxito</b>.\n\n<i>Por favor, revisen los resultados con atención.</i>"
            f"\n\n{fechaHora()}"
        )
        bot.send_message(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, text=texto, parse_mode="HTML")
    elif tipo_novedad == "listadoAbonados":
        texto_inicial = f"<b>📹  LISTADO DE ABONADOS:</b>\n{fechaHora()}\n\n"
        grupos_abonados = [listadoAbonados[i:i + 25] for i in range(0, len(listadoAbonados), 25)]
        for grupo in grupos_abonados:
            mensaje_grupo = texto_inicial
            for abonado in grupo:
                time.sleep(1)
                mensaje_grupo += f"🛑  {abonado}\n"
            bot.send_message(chat_id=CHAT_ID_ROBOT_REPORTE_SEGURIDAD, text=mensaje_grupo, parse_mode="HTML")
            texto_inicial = ''