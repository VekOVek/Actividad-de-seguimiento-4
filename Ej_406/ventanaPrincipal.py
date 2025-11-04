import tkinter as tk
from tkinter import messagebox
from vendedor import Vendedor

class VentanaPrincipal:
    def __init__(self, root):
        self.root = root
        self.root.title('TEF Vendedor')
        self.root.resizable(False, False)

        # -------- Frame Principal --------
        framePrincipal = tk.LabelFrame(self.root, padx=40, pady=25)
        framePrincipal.pack()

        # -------- Captura de los Entries --------
        self.nombre = tk.StringVar()
        self.apellidos = tk.StringVar()
        self.edad = tk.StringVar()

        # -------- Widgets --------

        # /// Labels ///
        lbl_nombre = tk.Label(framePrincipal, text='Nombre:')
        lbl_apellidos = tk.Label(framePrincipal, text='Apellidos:')
        lbl_edad = tk.Label(framePrincipal, text='Edad:')

        # /// Entries ///
        self.entry_nombre = tk.Entry(framePrincipal, width=20, textvariable=self.nombre)
        self.entry_apellidos = tk.Entry(framePrincipal, width=20, textvariable=self.apellidos)
        self.entry_edad = tk.Entry(framePrincipal, width=20, textvariable=self.edad)

        # /// Buttons ///
        btn_verificar = tk.Button(framePrincipal, text='Verificar', width=15, padx=3, pady=3, command=self.verificar)
        btn_limpiar = tk.Button(framePrincipal, text='Limpiar', width=15, padx=3, pady=3, command=self.limpiar)

        #### Mostramos con Grid ####
        lbl_nombre.grid(row=0, column=0, pady=8, sticky='w')
        lbl_apellidos.grid(row=1, column=0, pady=8, sticky='w')
        lbl_edad.grid(row=2, column=0, pady=8, sticky='w')

        self.entry_nombre.grid(row=0, column=1, padx=20)
        self.entry_apellidos.grid(row=1, column=1, padx=20)
        self.entry_edad.grid(row=2, column=1, padx=20)

        btn_verificar.grid(row=3, column=0, pady=10)
        btn_limpiar.grid(row=3, column=1, pady=10)

    def verificar(self):
        try:
            nombre = self.nombre.get() or None
            apellidos = self.apellidos.get() or None
            edad = self.edad.get() or None

            # Creamos un Objeto vendedor (Acá la clase implementa las verificaciones)
            vendedor = Vendedor(nombre, apellidos, edad)
            print(vendedor.nombre, vendedor.apellidos, vendedor.edad)

        # Verificamos que se haya creado correctamente el Objeto para usar todos sus atributos
        except Exception as e:
            messagebox.showerror('Error', '¡Arregla los datos para continuar!')

        finally:
            messagebox.showinfo('Finally (TEF Vendedor)', '¡TEF funcionó exitosamente!')

    def limpiar(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_apellidos.delete(0, tk.END)
        self.entry_edad.delete(0, tk.END)