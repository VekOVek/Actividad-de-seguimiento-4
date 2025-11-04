import tkinter as tk
from tkinter import messagebox
from calculos import Calculos

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title('TEF Cálculos Numéricos')
        self.root.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.root, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Captura del Entry --------
        self.numero = tk.StringVar()
        self.res_logaritmo_neperiano = tk.StringVar()
        self.res_raiz_cuadrada = tk.StringVar()

        # -------- Widgets --------

        # /// Labels ///
        lbl_numero = tk.Label(framePrincipal, text='Número:')
        lbl_logaritmo_neperiano = tk.Label(framePrincipal, text='Logaritmo Neperiano:')
        lbl_raiz_cuadrada = tk.Label(framePrincipal, text='Raíz Cuadrada:')

        # /// Entries ///
        self.entry_numero = tk.Entry(framePrincipal, width=20, textvariable=self.numero)
        self.entry_logaritmo_neperiano = tk.Entry(framePrincipal, width=20, textvariable=self.res_logaritmo_neperiano)
        self.entry_raiz_cuadrada = tk.Entry(framePrincipal, width=20, textvariable=self.res_raiz_cuadrada)

        # /// Buttons ///
        btn_calcular = tk.Button(framePrincipal, text='Calcular', width=15, padx=3, pady=3, command=self.calcular)
        btn_limpiar = tk.Button(framePrincipal, text='Limpiar', width=15, padx=3, pady=3, command=self.limpiar)

        #### Mostramos con Grid ####
        lbl_numero.grid(row=0, column=0, pady=8, sticky='w')
        lbl_logaritmo_neperiano.grid(row=1, column=0, pady=8, sticky='w')
        lbl_raiz_cuadrada.grid(row=2, column=0, pady=8, sticky='w')

        self.entry_numero.grid(row=0, column=1, padx=20)
        self.entry_logaritmo_neperiano.grid(row=1, column=1, padx=20)
        self.entry_raiz_cuadrada.grid(row=2, column=1, padx=20)

        btn_calcular.grid(row=3, column=0, pady=10)
        btn_limpiar.grid(row=3, column=1, pady=10)

        #### Deshabilitamos donde mostraremos resultados ####
        self.entry_logaritmo_neperiano.config(state='disabled')
        self.entry_raiz_cuadrada.config(state='disabled')

    def calcular(self):
        try:
            numero = float(self.numero.get())

            # Validamos que el número sea positivo para poder realizar los cálculos
            # No incluimos el cero en los cálculos ya que el logaritmo en 0 tiende a menos infinito
            if numero <= 0: raise Exception('El número ingresado debe ser positivo')

            self.res_logaritmo_neperiano.set(Calculos.calcular_log_neperiano(numero))
            self.res_raiz_cuadrada.set(Calculos.calcular_raiz_cuadrada(numero))

        except Exception as e:
            messagebox.showerror('Error', e)

        finally:
            messagebox.showinfo('Finally (TEF Cálculos Numéricos)', '¡TEF funcionó exitosamente!')

    def limpiar(self):
        self.entry_numero.delete(0, tk.END)
        self.res_logaritmo_neperiano.set('')
        self.res_raiz_cuadrada.set('')