import shutil, os


def limpiar_pythonCache():
    try:
        shutil.rmtree("__pycache__")
        print("✅  Eliminado 'pycache' correctamente")
    except FileNotFoundError:
        print("❌  No existe __pycache__")


def vaciar_carpetas(nombreCarpeta):
    ruta = os.getcwd()
    for nombre_carpeta in nombreCarpeta:
        ruta_guardar = os.path.join(ruta, nombre_carpeta)
        archivos = os.listdir(ruta_guardar)
        for archivo in archivos:
            ruta_archivo = os.path.join(ruta_guardar, archivo)
            os.remove(ruta_archivo)
        print(f"✅  Eliminado contenido '{nombre_carpeta}'")