import tkinter as tk
import estadoGlobal
from programador import Programador
from validaciones import Validaciones
from tkinter import messagebox

class VentanaProgramador:
    def __init__(self, ventanaProgramador):
        self.ventanaProgramador = ventanaProgramador
        self.ventanaProgramador.title('Crear y Agregar Programador')
        self.ventanaProgramador.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.ventanaProgramador, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Captura de los Entries --------
        self.nombre_programador = tk.StringVar()
        self.apellidos_programador = tk.StringVar()

        # -------- Widgets --------

        # /// Labels ///
        lbl_programador = tk.Label(framePrincipal, text='PROGRAMADOR')
        lbl_nombre = tk.Label(framePrincipal, text='Nombre:')
        lbl_apellidos = tk.Label(framePrincipal, text='Apellidos:')

        # /// Entries ///
        self.entry_nombre = tk.Entry(framePrincipal, textvariable=self.nombre_programador, width=20)
        self.entry_apellidos = tk.Entry(framePrincipal, textvariable=self.apellidos_programador, width=20)

        # /// Buttons ///
        btn_agregar = tk.Button(framePrincipal, text='Añadir', width=15, padx=3, pady=3, command=self.agregar)
        btn_limpiar = tk.Button(framePrincipal, text='Limpiar', width=15, padx=3, pady=3, command=self.limpiar)

        #### Mostramos con Grid ####
        lbl_programador.grid(row=0, column=0, pady=8, sticky='w')
        lbl_nombre.grid(row=1, column=0, pady=8, sticky='w')
        lbl_apellidos.grid(row=2, column=0, pady=8, sticky='w')

        self.entry_nombre.grid(row=1, column=1, padx=20)
        self.entry_apellidos.grid(row=2, column=1, padx=20)

        btn_agregar.grid(row=3, column=0, pady=10)
        btn_limpiar.grid(row=3, column=1, pady=10)

    # -------- Funciones para los Botones --------
    def agregar(self):
        # Validamos que los en los campos no hayan más de 20 caracteres y que no sean numéricos
        try:
            if Validaciones.estaCompleto(): raise Exception('No se pueden agregar más programadores (Máximo integrantes: 3)')
            if Validaciones.validarCampos([self.nombre_programador.get(), self.apellidos_programador.get()]):
                programador = Programador(self.nombre_programador.get(), self.apellidos_programador.get())
                estadoGlobal.equipo_programacion.programadores.append(programador)
                messagebox.showinfo('¡Programador Agregado!', f'El programador: {programador.nombre} {programador.apellidos} fue agregado correctamente!', parent=self.ventanaProgramador)
        except Exception as e:
            messagebox.showerror('Error', e, parent=self.ventanaProgramador)

    def limpiar(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)