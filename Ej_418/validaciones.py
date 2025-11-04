import estadoGlobal

class Validaciones:
    @staticmethod
    def existeEquipo():
        if estadoGlobal.equipo_programacion == None:
            raise Exception('¡Debes crear un equipo primero!')
        return True
    
    @staticmethod
    def validarCampos(lista_de_textos):
        for texto in lista_de_textos:
            if texto == '': raise Exception('Ningún Campo puede estar vacío')
            if len(texto) >= 20: raise Exception('Ninguna de las entradas puede tener 20 o más caracteres')
            for char in texto:
                if char.isdigit(): raise Exception('Las entradas no pueden tener números')
        return True
    
    @staticmethod
    def estaCompleto():
        if len(estadoGlobal.equipo_programacion.programadores) == 3:
            return True
        return False
    
    @staticmethod
    def cumpleMinIntegrantes():
        if len(estadoGlobal.equipo_programacion.programadores) == 0: raise Exception('El equipo debe tener por lo menos un integrante')
        return True