import time, os, pyautogui
import pytesseract
from PIL import ImageGrab
from tratamiento_datosImagenes import obtenerRutaImagenes, obtenerCoordenadas_ImagenPantalla
from paso01_vaciarContenido import vaciar_carpetas
from paso05_irregularidadesConexionAbonados import reiniciarAplicativo


def capturar_bateriaAbonado():
    while True:
        try:
            time.sleep(1)
            ruta_imagen = obtenerRutaImagenes("buscar_palabra_bateria.png")
            coordenadas = obtenerCoordenadas_ImagenPantalla(ruta_imagen)
            if coordenadas != "error":
                print(f"\n⚡️ Iniciando la captura de bateria: \n{coordenadas}")
                nueva_x = coordenadas[0] + 42
                nueva_y = coordenadas[1]
                nuevo_ancho = 27
                nuevo_alto = 20
                time.sleep(2)
                captura = ImageGrab.grab(bbox=(nueva_x, nueva_y, nueva_x + nuevo_ancho, nueva_y + nuevo_alto))
                time.sleep(1)
                ruta_actual = os.getcwd()
                ruta_errores = os.path.join(ruta_actual, "bateria")
                ruta_guardado = os.path.join(ruta_errores, 'bateria.png')
                captura.save(ruta_guardado)
                time.sleep(1)
                bateria_extraida = pytesseract.image_to_string(captura)
                print(bateria_extraida)
                time.sleep(1)
                bateria_convertida_string = bateria_extraida.replace(",", ".") 
                print(bateria_convertida_string)
                time.sleep(1)
                bateria_final_convertida_float = float(bateria_convertida_string)
                print(f"Bateria Abonado: {bateria_final_convertida_float}")
                time.sleep(1)
                vaciar_carpetas(["bateria"])
                time.sleep(1)
                return bateria_final_convertida_float
            else:
                print("❌ 🔋 No fue encontrada la imagen de bateria.")
                time.sleep(1)
                vaciar_carpetas(["bateria"])
                time.sleep(1)
                continue
        except Exception as e:
            time.sleep(1)
            vaciar_carpetas(["bateria"])
            continue


def actualizar_fechaAbonado(abonado, codigo):
    try:   
        while True:
            rutaImagen_botonReloj = obtenerRutaImagenes("btn_reloj.png")
            coordenadasImagen_botonReloj = obtenerCoordenadas_ImagenPantalla(rutaImagen_botonReloj)
            if coordenadasImagen_botonReloj:
                time.sleep(1)
                print(coordenadasImagen_botonReloj)
                time.sleep(1)
                pyautogui.click(coordenadasImagen_botonReloj)
                time.sleep(1)
                pyautogui.press("up")
                time.sleep(1)
                rutaImagen_botonOk = obtenerRutaImagenes("btn_ok.png")
                coordenadasImagen_botonOk = obtenerCoordenadas_ImagenPantalla(rutaImagen_botonOk)
                time.sleep(1)
                pyautogui.move(coordenadasImagen_botonOk)
                time.sleep(1)
                pyautogui.click(coordenadasImagen_botonOk)
                time.sleep(1)
                return True
            else:
                continue
    except Exception as e:
        time.sleep(1)
        reiniciarAplicativo(abonado, codigo, e) 
