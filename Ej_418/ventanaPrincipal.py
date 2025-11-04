import tkinter as tk
import estadoGlobal
from tkinter import messagebox
from ventanaProgramador import VentanaProgramador
from ventanaValidado import VentanaValidado
from validaciones import Validaciones
from equipo import Equipo

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title('TEF Equipo Maratón Programación')
        self.root.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.root, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Captura todos los Entries --------
        self.nombre_equipo = tk.StringVar()
        self.universidad = tk.StringVar()
        self.lenguaje_programacion = tk.StringVar()

        # -------- Widgets --------

        # /// Labels ///
        lbl_nombre_equipo = tk.Label(framePrincipal, text='Nombre del Equipo:')
        lbl_universidad = tk.Label(framePrincipal, text='Universidad:')
        lbl_lenguaje_programacion = tk.Label(framePrincipal, text='Lenguaje de Programación:')
        lbl_minimo_integrantes = tk.Label(framePrincipal, text='Mínimo Integrantes: 1')
        lbl_maximo_integrantes = tk.Label(framePrincipal, text='Máximo Integrantes: 3')

        # /// Entries ///
        self.entry_nombre_equipo = tk.Entry(framePrincipal, textvariable=self.nombre_equipo, width=20)
        self.entry_universidad = tk.Entry(framePrincipal, textvariable=self.universidad, width=20)
        self.entry_lenguaje_programacion = tk.Entry(framePrincipal, textvariable=self.lenguaje_programacion, width=20)

        # /// Buttons ///
        btn_agregar_integrante = tk.Button(framePrincipal, text='Añadir Integrante', width=15, padx=3, pady=3, command=self.abrir_ventana_programador)
        btn_crear_equipo = tk.Button(framePrincipal, text='Crear Equipo', width=15, padx=3, pady=3, command=self.crear_equipo)
        btn_limpiar = tk.Button(framePrincipal, text='Limpiar', width=15, padx=3, pady=3, command=self.limpiar)
        btn_validar_equipo = tk.Button(framePrincipal, text='Validar Equipo', width=15, padx=3, pady=3, command=self.validar_equipo)

        #### Mostramos con Grid ####
        lbl_nombre_equipo.grid(row=0, column=0, pady=8, sticky='w')
        lbl_universidad.grid(row=1, column=0, pady=8, sticky='w')
        lbl_lenguaje_programacion.grid(row=2, column=0, pady=8, sticky='w')
        lbl_minimo_integrantes.grid(row=5, column=0, pady=8, sticky='w')
        lbl_maximo_integrantes.grid(row=6, column=0, sticky='w')

        self.entry_nombre_equipo.grid(row=0, column=1, padx=20)
        self.entry_universidad.grid(row=1, column=1, padx=20)
        self.entry_lenguaje_programacion.grid(row=2, column=1, padx=20)

        btn_agregar_integrante.grid(row=3, column=0, pady=10)
        btn_crear_equipo.grid(row=3, column=1, pady=10)
        btn_limpiar.grid(row=4, column=0, pady=10)
        btn_validar_equipo.grid(row=4, column=1, pady=10)

    # -------- Funciones para los Botones --------
    def abrir_ventana_programador(self):
        # Validamos que exista el equipo antes de agregar integrantes
        try:
            if Validaciones.existeEquipo():
                ventanaProgramador = tk.Toplevel(self.root)
                app = VentanaProgramador(ventanaProgramador)
        except Exception as e:
            messagebox.showerror('Error', e)

    def crear_equipo(self):
        try:
            # Validamos que todos los campos tengan menos de 20 caracteres y que no tengan nada numérico
            respuesta = True
            if estadoGlobal.equipo_programacion != None:
                respuesta = messagebox.askyesno('Creación de Equipo en Curso', 'Al parecer no has validado el equipo que estabas creando ¿Deseas crear uno nuevo con los datos que están en las entradas? (Borrarás los datos del equipo anterior)')
            
            if respuesta:
                if Validaciones.validarCampos([self.nombre_equipo.get(), self.universidad.get(), self.lenguaje_programacion.get()]):
                    estadoGlobal.equipo_programacion = Equipo(self.nombre_equipo.get(), self.universidad.get(), self.lenguaje_programacion.get())
                    messagebox.showinfo('Creación de Equipo', f'Tu equipo: {self.nombre_equipo.get()} fue creador correctamente')
        except Exception as e:
            messagebox.showerror('Error', e)

    def validar_equipo(self):
        try:
            Validaciones.existeEquipo() # Validamos que exista por lo menos 1 programador en el equipo
            if Validaciones.cumpleMinIntegrantes():
                respuesta = messagebox.askyesno('Validar Equipo', 'Al validar el equipo, ya no podrá agregar más programadores y tendrá que crear uno nuevo ¿Desea Continuar?')
                
                if respuesta:
                    ventanaValidado = tk.Toplevel(self.root)
                    app = VentanaValidado(ventanaValidado)
                    estadoGlobal.equipo_programacion = None
                else: 
                    pass
        except Exception as e:
            messagebox.showerror('Error', e)

    def limpiar(self):
        self.entry_nombre_equipo.delete(0, tk.END)
        self.entry_universidad.delete(0, tk.END)
        self.entry_lenguaje_programacion.delete(0, tk.END)