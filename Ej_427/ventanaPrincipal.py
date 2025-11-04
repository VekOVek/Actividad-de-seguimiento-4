import os
import tkinter as tk
from tkinter import messagebox
from ventanaArchivo import VentanaArchivo

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title('Lector de Archivos')
        self.root.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.root, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Captura del Entry --------
        self.ruta_archivo = tk.StringVar()

        # -------- Widgets --------

        # /// Label ///
        lbl_ruta_archivo = tk.Label(framePrincipal, text='Ruta del Archivo txt: ')

        # /// Entry ///
        self.entry_ruta_archivo = tk.Entry(framePrincipal, textvariable=self.ruta_archivo, width=40)

        # /// Button ///
        btn_abrir_archivo = tk.Button(framePrincipal, text='Abrir Archivo', width=15, padx=3, pady=3, command=self.abrir_ventana_archivo)

        #### Mostramos con Grid ####
        lbl_ruta_archivo.grid(row=0, column=0, pady=8, sticky='w')
        self.entry_ruta_archivo.grid(row=0, column=1, padx=10)
        btn_abrir_archivo.grid(row=1, column=1, pady=10)

    def abrir_ventana_archivo(self):
        try:
            # Verificamos que el campo no esté vacío
            if self.ruta_archivo.get() == '': raise Exception('La ruta del archivo no puede estar vacía')

            # Verificamos que se esté apuntando a un archivo .txt
            if not self.ruta_archivo.get().endswith('.txt'): raise Exception('No es posible abrir el archivo: debes apuntar hacia un archivo .txt')

            # Probamos que exista y se pueda abrir
            with open(self.ruta_archivo.get(), 'r', encoding='utf-8'): # Lanza error si no se encuentra, no se puede acceder u ocurre algo inesperado y lo atrapa en el except
                print('¡El archivo se pudo abrir correctamente!')

            # Después de las verificaciones, pasamos el nombre y ruta del archivo a la ventana donde se mostrará
            nombre_archivo = os.path.basename(self.ruta_archivo.get())
            ventanaArchivo = tk.Toplevel(self.root)
            app = VentanaArchivo(ventanaArchivo, self.ruta_archivo.get(), nombre_archivo)
        except Exception as e:
            messagebox.showerror('Error', e)