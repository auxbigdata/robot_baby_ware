import os, pyautogui, time, datetime


def obtenerRutaImagenes(nombre_imagen):
    ruta_imagen = os.path.join(os.getcwd(), "img", nombre_imagen)
    if os.path.exists(ruta_imagen) and os.path.isfile(ruta_imagen): print(f"✅ Ruta imagen: {ruta_imagen}"); return ruta_imagen
    print(f"❌ No existe la imagen ({nombre_imagen}) en la carpeta"); return False
    

def obtenerCoordenadas_ImagenPantalla(ruta_imagen):
    try:
        coordenadas = pyautogui.locateOnScreen(ruta_imagen, confidence=0.9)
        print(f"✅ Coordenadas imagen: {coordenadas}")
        return coordenadas
    except Exception:
        print(f"❌  No hay Imagen.")
        return "error"


def obtener_capturarPantalla(abonado, codigo, carpeta):
    while True:
        time.sleep(1)
        dia_actual = datetime.datetime.now()
        fecha_actual = dia_actual.strftime("%Y-%m-%d_%H-%M-%S")
        abonado_con_underline = abonado.replace(" ", "_")
        nombre_archivo = f"{codigo}_{abonado_con_underline}_{fecha_actual}.png"
        ruta_actual = os.getcwd()
        ruta_errores = os.path.join(ruta_actual, carpeta)
        ruta_imagen = os.path.join(ruta_errores, nombre_archivo)
        try:
            pyautogui.screenshot(ruta_imagen)
            print(f"✅  Falla capturada --> Nombre: {nombre_archivo} --> carpeta: {carpeta}")
            return ruta_imagen
        except Exception as e:
            print(f"❌  Error al capturar: {e}")
            continue


def obtener_todasRutasImagenes(carpeta):
    ruta_actual = os.getcwd()
    carpeta_imagenes = os.path.join(ruta_actual, carpeta)
    if not os.path.exists(carpeta_imagenes) or not os.path.isdir(carpeta_imagenes):
        print(f"❌  La carpeta '{carpeta_imagenes}' no existe")
        return None
    listaImagenes = []
    for nombre_imagen in os.listdir(carpeta_imagenes):
        ruta_imagen = os.path.join(carpeta_imagenes, nombre_imagen)
        if os.path.isfile(ruta_imagen):
            listaImagenes.append((nombre_imagen, ruta_imagen))
    return listaImagenes