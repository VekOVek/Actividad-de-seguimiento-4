from tkinter import messagebox

class Vendedor:
    def __init__(self, nombre, apellidos, edad):
        # Creación y validaciones
        try:
            if nombre is None or apellidos is None: raise Exception('Todos los campos deben estar llenos')
            
            else:
                self.nombre = ''
                self.apellidos = ''

                # Repetimos algo de código para las validaciones, podemos hacer una función propia para validaciones, pero no vamos a escalar más este programa
                # Lo dejaremos así por ahora
                for char in nombre:
                    if char.isdigit(): raise Exception('Los nombres y apellidos no pueden tener números')
                    else: self.nombre += char

                for char in apellidos:
                    if char.isdigit(): raise Exception('Los nombres y apellidos no pueden tener números')
                    else: self.apellidos += char
        
            # Validamos Edad
            edad = int(edad)
            
            if (edad < 0) or (edad > 120):
                raise Exception('El vendedor no puede tener edad negativa ni mayor a 120 años')
            elif edad < 18:
                raise Exception('El vendedor debe ser mayor de 18 años')
            else:
                self.edad = edad
            
            messagebox.showinfo('¡Verificación Exitosa!', f'¡El vendedor ha sido verificado correctamente!\n\nNombre: {self.nombre}\nApellidos: {self.apellidos}\nEdad: {self.edad}')
            
        except Exception as e:
            messagebox.showerror('Error', e)