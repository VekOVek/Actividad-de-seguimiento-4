import tkinter as tk

class VentanaArchivo:
    def __init__(self, ventanaArchivo, ruta_archivo, nombre_archivo):
        self.ventanaArchivo = ventanaArchivo
        self.ventanaArchivo.title(nombre_archivo)
        self.ventanaArchivo.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.Frame(self.ventanaArchivo)
        framePrincipal.pack()

        # -------- Scrollbar --------
        scroll = tk.Scrollbar(framePrincipal)
        scroll.pack(side='right', fill='y')

        # -------- Leemos y mostramos cada línea del archivo --------

        # Si llegamos hasta aquí, es porque la ruta es correcta y se pasó el try-except correctamente, no es necesario usarlo acá
        with open(ruta_archivo, 'r', encoding='utf-8') as archivo:
            texto = archivo.readlines()

        widget_texto = tk.Text(framePrincipal, wrap='word', yscrollcommand=scroll.set, width=80, height=40)

        for linea in texto:
            widget_texto.insert('end', linea)

        scroll.config(command=widget_texto.yview)
        widget_texto.config(state='disabled')
        widget_texto.pack(padx=20, pady=20)