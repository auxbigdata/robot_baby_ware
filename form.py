import time, os, subprocess
from tkinter import Tk, Label, Button
from PIL import Image, ImageTk
from instrucciones import msm_ejecutar_robot
from paso03_gestionProcesosAplicativo import cerrarProceso_babyware, cerrarProceso_python


def clickBoton_lanzarAplicativo():
    time.sleep(1)
    subprocess.Popen(['python', 'horarios.py'])
    time.sleep(1)
    msm_ejecutar_robot()
    time.sleep(1)


def clickBton_cancelarEjecucion():
    cerrarProceso_babyware()
    cerrarProceso_python()


def formulario_EjecucionBabyware():
    formulario = Tk()
    formulario.geometry("400x180")
    formulario.resizable(0, 0)
    formulario.title("CONSUERTE AREA TI.")
    formulario.configure(background='#FFFFFF')
    ruta_imagen = os.path.join(os.getcwd(), "icon", "img-title-form-robot.png")
    imagen = Image.open(ruta_imagen)
    imagen = ImageTk.PhotoImage(imagen)
    imagen_label = Label(formulario, image=imagen, bg="#FFFFFF")
    imagen_label.grid(row=0, column=0, columnspan=2, padx=10, pady=10)
    ejecutar_btn = Button(formulario, text='Execute', font=('Arial', 12, 'bold'), bg="#0996f7", fg="#FFFFFF", width=15, command=clickBoton_lanzarAplicativo)
    ejecutar_btn.grid(row=1, column=0, padx=20, pady=(10, 20), sticky="e")
    cerrar_btn = Button(formulario, text='Cancel', font=('Arial', 12, 'bold'), bg="#f36203", fg="#FFFFFF", width=15, command=clickBton_cancelarEjecucion)
    cerrar_btn.grid(row=1, column=1, padx=20, pady=(10, 20), sticky="w")
    formulario.mainloop()


formulario_EjecucionBabyware()


