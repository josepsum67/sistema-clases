from Persona import Persona

class Empleado(Persona):

    idEmpleado = 0
    fechaContrato = ""
    salario = float
    idDepartamento = 0
    idEstado = 1

    def __init__(self, rut, nombre, correo, telefono, id_emp, salario):
        super().__init__(rut, nombre, correo, telefono)
        self.idEmpleado = id_emp
        self.fechaContrato = ""
        self.idDepartamento = 0
        self.salario = salario

        pass

    def getSalario(self):
        return self.salario
    
    def setSalario(self, salario):
        self.salario = salario

    def calcular_sueldo(self):
        return self.salario


    
