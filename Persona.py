class Persona():
    rutPersona = ""
    nombrePersona = ""
    correoPersona = ""
    telefonoPersona = ""

    def __init__(self, rut, nombre, correo, telefono):
        self.rutPersona = rut
        self.nombrePersona = nombre
        self.correoPersona = correo
        self.telefonoPersona = telefono
        pass

    def getrutPersona(self):
        return self.rutPersona
    def setrutPersona(self,rutPersona):
        self.rutPersona = rutPersona

    def getnombrePersona(self):
        return self.nombrePersona
    def setnombrePersona(self,nombrePersona):
        self.nombrePersona = nombrePersona

    def getcorreoPersona(self):
        return self.correoPersona 
    def setcorreoPersona(self,correoPersona):
        self.correoPersona = correoPersona

    def gettelefonoPersona(self):
        return self.telefonoPersona 
    def settelefonoPersona(self,telefonoPersona):
        self.telefonoPersona = telefonoPersona