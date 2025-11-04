import tkinter as tk
from ventanaDivision import VentanaDivision
from ventanaTexto import VentanaTexto

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title('Pruebas TEF')
        self.root.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.root, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Widgets --------

        # /// Labels ///
        lbl_title = tk.Label(framePrincipal, text='Pruebas TEF (Try-Except-Finally)')

        # /// Buttons ///
        btn_div = tk.Button(framePrincipal, text='TEF División', padx=10, pady=5, width=15, command=self.abrir_ventana_div)
        btn_texto = tk.Button(framePrincipal, text='TEF Texto', padx=10, pady=5, width=15, command=self.abrir_ventana_texto)

        #### Los mostramos en pantalla usando Grid ####
        lbl_title.grid(row=0, column=0, columnspan=2, pady=15)
        btn_div.grid(row=1, column=0, padx=10)
        btn_texto.grid(row=1, column=1, padx=10)

    # ------- Funciones para abrir ventana para la prueba TEF deseada -------
    def abrir_ventana_div(self):
        ventanaDivision = tk.Toplevel(self.root)
        app = VentanaDivision(ventanaDivision)

    def abrir_ventana_texto(self):
        ventanaTexto = tk.Toplevel(self.root)
        app = VentanaTexto(ventanaTexto)