from os import system
import pymysql

class DAO:
    def __init__(self):
         pass

    def conectar(self):
         self.connection = pymysql.connect(
              host = "localhost",
              user = "root",
              password = "",
              database = "ecotech" 
         )
         self.cursor = self.connection.cursor()

    def desconectar(self):
         self.connection.close()

#--------------------------------------------------------------

def comprobar_id(self, id, tipo):

def comprobar_nombre(self, nombre, tipo):

def ingresar_empleado(self, empleado):

def desasignar_empleado(self, empleado):

def ingresar_proyecto(self, proyecto):

def asignar_empleado_proyecto(self, id_proy, id_emp):

def desasignar_empleado_proyecto(self, id_proy, id_emp):

def listar_empleados(self):

def listar_empleados_departamento(self, id_dep):

def consultar_sueldo(self, filtro):
     