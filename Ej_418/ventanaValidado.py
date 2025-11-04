import tkinter as tk
import estadoGlobal

class VentanaValidado:
    def __init__(self, ventanaValidado):
        self.ventanaValidado = ventanaValidado
        self.ventanaValidado.title('Resumen del Equipo Validado')
        self.ventanaValidado.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.ventanaValidado, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Widgets --------

        # -------- Información Equipo --------

        # /// Labels ///
        lbl_info_equipo = tk.Label(framePrincipal, text='------- INFO DEL EQUIPO -------')
        lbl_nombre_equipo = tk.Label(framePrincipal, text=f'Nombre del equipo: {estadoGlobal.equipo_programacion.nombre_equipo}')
        lbl_universidad = tk.Label(framePrincipal, text=f'Universidad: {estadoGlobal.equipo_programacion.universidad}')
        lbl_lenguaje_programacion = tk.Label(framePrincipal, text=f'Lenguaje de Programación: {estadoGlobal.equipo_programacion.lenguaje_programacion}')

        #### Mostramos con Grid la finromación del equipo ####
        lbl_info_equipo.grid(row=0, column=0, pady=8, sticky='w')
        lbl_nombre_equipo.grid(row=1, column=0, pady=8, sticky='w')
        lbl_universidad.grid(row=2, column=0, pady=8, sticky='w')
        lbl_lenguaje_programacion.grid(row=3, column=0, pady=8, sticky='w')

        # -------- Información Programadores --------

        # /// Labels ///
        lbl_info_programadores = tk.Label(framePrincipal, text='------- INFO PROGRAMADORES -------')
        lbl_info_programadores.grid(row=4, column=0, pady=8, sticky='w') # Mostramos antes de aplicar el bucle

        #### Mostramos la info de cada programador ###
        row_index = 5
        for programador in estadoGlobal.equipo_programacion.programadores:
            tk.Label(framePrincipal, text=f'{programador.nombre} {programador.apellidos}').grid(row=row_index, column=0, pady=8, sticky='w')
            row_index += 1

        # /// Buttons ///
        btn_cerrar = tk.Button(framePrincipal, text='Cerrar', width=15, padx=3, pady=3, command=self.cerrar)
        btn_cerrar.grid(row=row_index, column=1, pady=10)

    def cerrar(self):
        self.ventanaValidado.destroy()