import tkinter as tk
from tkinter import messagebox

class VentanaTexto:
    def __init__(self, ventanaTexto):
        self.ventanaTexto = ventanaTexto
        self.ventanaTexto.title('TEF Texto')
        self.ventanaTexto.resizable(False, False)

        # Frame Principal Texto
        frame_texto = tk.LabelFrame(self.ventanaTexto, padx=30, pady=30)
        frame_texto.pack()

        # ------- Widgets -------

        #### Captura del Entry ####
        self.texto_plano = tk.StringVar()

        # /// Labels ///
        lbl_texto = tk.Label(frame_texto, text='Texto Plano:')
        self.lbl_texto_encriptado = tk.Label(frame_texto, text='Texto Encriptado:')

        # /// Entry ///
        self.entry_texto_plano = tk.Entry(frame_texto, width=30, textvariable=self.texto_plano)
        
        # /// Buttons ///
        btn_encriptar = tk.Button(frame_texto, text='Encriptar', width=15, padx=3, pady=3, command= self.cifrado_ROT13)
        btn_limpiar = tk.Button(frame_texto, text='Limpiar', width=15, padx=3, pady=3, command=self.limpiar)

        #### Mostramos con Grid ####
        lbl_texto.grid(row=0, column=0, pady=8, sticky='w')
        self.entry_texto_plano.grid(row=0, column=1, padx=20)

        self.lbl_texto_encriptado.grid(row=1, column=0, pady=8, sticky='w')

        btn_encriptar.grid(row=2, column=0, pady=10)
        btn_limpiar.grid(row=2, column=1, pady=10)

    def cifrado_ROT13(self):
        try:
            alfabeto = 'abcdefghijklmnopqrstuvwxyz'
            texto_plano = self.texto_plano.get() or None
            texto_plano = texto_plano.lower() # Acá sale el error si no hay texto
            texto_encriptado = ''

            for char in texto_plano:
                index = alfabeto.index(char)
                texto_encriptado += alfabeto[(index + 13) % 26]

            self.lbl_texto_encriptado.config(text=f'Texto Encriptado: {texto_encriptado}')
        except Exception as e:
            messagebox.showerror('Error', e, parent=self.ventanaTexto)
        finally:
            messagebox.showinfo('Finally (TEF Texto)', '¡TEF funcionó exitosamente!', parent=self.ventanaTexto)

    def limpiar(self):
        self.entry_texto_plano.delete(0, tk.END)