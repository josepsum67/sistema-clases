from os import system
from Persona import Persona

class Gerente(Persona):
    idGerente = 0
    bonoGestion = 0
    areaLiderada = ""


    def __init__(self, rut, nombre, correo, tel, id_ger, bono, area):
        super().__init__(rut, nombre,correo, tel)
        self.idGerente = id_ger
        self.bonoGestion = bono
        self.areaGiderada = area

        pass

    def getbonoGestion(self):
        return self.bonoGestion
    
    def setbonoGestion(self, bono):
        self.bonoGestion = bono

    
