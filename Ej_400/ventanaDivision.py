import tkinter as tk
from tkinter import messagebox

class VentanaDivision:
    def __init__(self, ventanaDivison):
        self.ventanaDivision = ventanaDivison
        self.ventanaDivision.title('TEF División')
        self.ventanaDivision.resizable(False, False)

        # ------- Frame Principal División -------
        frame_div = tk.LabelFrame(self.ventanaDivision, padx=30, pady=30)
        frame_div.pack()

        # ------- Widgets -------
        
        #### Captura de los Entries ####
        self.dividendo = tk.StringVar()
        self.divisor = tk.StringVar()

        # /// Labels ///
        lbl_dividendo = tk.Label(frame_div, text='Dividendo:')
        lbl_divisor = tk.Label(frame_div, text='Divisor:')

        self.lbl_resultado = tk.Label(frame_div, text='Resultado:') # Lo usaremos en los siguientes métodos (uso del self)

        # /// Entries ///
        self.entry_dividendo = tk.Entry(frame_div, width=20, textvariable=self.dividendo) # Lo usaremos en los siguientes métodos (uso del self)
        self.entry_divisor = tk.Entry(frame_div, width=20, textvariable=self.divisor) # Lo usaremos en los siguientes métodos (uso del self)

        # /// Buttons ///
        btn_calcular = tk.Button(frame_div, text='Calcular', width=15, padx=3, pady=3, command=self.calcular)
        btn_limpiar = tk.Button(frame_div, text='Limpiar', width=15, padx=3, pady=3, command=self.limpiar)

        #### Los mostramos con Grid ####
        lbl_dividendo.grid(row=0, column=0, pady=8, sticky='w')
        lbl_divisor.grid(row=1, column=0, pady=8, sticky='w')

        self.lbl_resultado.grid(row=2, column=0, pady=8, sticky='w')

        self.entry_dividendo.grid(row=0, column=1, padx=20)
        self.entry_divisor.grid(row=1, column=1, padx=20)

        btn_calcular.grid(row=3, pady=10, column=0)
        btn_limpiar.grid(row=3, pady=10, column=1)

    # ------- Funciones para los Botones -------
    def calcular(self):
        # TEF (Try-Except-Finally)
        try:
            self.lbl_resultado.config(text=f'Resultado: {round(float(self.dividendo.get()) / float(self.divisor.get()), 4)}')
        except Exception as e:
            messagebox.showerror('Error', e, parent=self.ventanaDivision) # Manejamos Error de División Entre Cero y de Conversión a Float si se ingresan caracteres en lugar de números
        finally:
            messagebox.showinfo('Finally (TEF División)', '¡TEF funcionó exitosamente!', parent=self.ventanaDivision)

    def limpiar(self):
        self.entry_dividendo.delete(0, tk.END)
        self.entry_divisor.delete(0, tk.END)