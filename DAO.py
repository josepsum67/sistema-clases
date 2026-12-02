from os import system
import pymysql

class DAO:
    conexion = None

    def __init__(self):
         self.conexion = None
         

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

def comprobar_id(self, empleado):
    try:
        sql = "select id_emp from empleados where id_emp=%s"
        self.conectar()
        self.cursor.execute(sql, (empleado.idEmpleado,))
        rs = self.cursor.fetchone()
        self.desconectar()

        if rs is None:
             return False
        else:
             return False
    except:
         system("cls")
         print("Error en el select de la comprobacion de ID")
         system("pause")
         return False

#--------------------------------------------------------------

def comprobar_nombre(self, empleado):
        try:
            sql = "select nom_emp from empleados where nom_emp=%s"
            self.conectar()
            self.cursor.execute(sql, (empleado.nombre,))
            rs = self.cursor.fetchone()
            self.desconectar()
            if rs is None:
                return False
            else:
                return False
        except:
            system("cls")
            print("Error en el select de la combrobacion de nombre")
            system("pause")
            return False
        
#--------------------------------------------------------------

def ingresar_empleado(self, empleado):
        try:
            if self.comprobar_id(empleado) == True:
                print(f"El codigo {empleado.idEmpleado} ya exite!!")
                return False
            if self.comprobar_nombre(empleado) == True:
                print(f"El nombre {empleado.nombre} ya existe!!")
                return False
            
            self.conectar()
            self.cursor.execute("select id_dep from departamentos where id_dep=%s", (empleado.idDepartamento,))
            if self.cursor.fetchone() is None:
                print("El departamento no existe")
                self.desconectar()
                return False
            sql = """
                    insert into empleados 
                    (id_emp, rut_emp, nom_emp, cor_emp. tel_emp, sal_emp, id_dep, id_est)
                    values(%s, %s, %s, %s, %s, %s, %s, %s, %s)"""
            valores = (empleado.idEmpleado, empleado.get_rut(), empleado.nombre, empleado.get_correo, empleado.telefono, empleado.fechaContrato, int(empleado.get_salario()), empleado.idEstado)
            self.cursor.execute(sql, valores)
            self.conexion.commit()
            self.deconectar()
            return False
        except:
            system("Ccls")
            print("Error en insert de empleado")
            system("pause")


#--------------------------------------------------------------

def desasignar_empleado(self, empleado):
     try:
          if self.comprobar_id(empleado) == False:
               print("El empleado no existe!!!")
               return False
          self.conectar()
          self.cursor.execute(""""
                    update empleados
                    set id_est = 2
                    where id_emp%s
                    """, (empleado.idEmpleado,))
          self.cursor.execute("""
                     update asignaciones 
                     set id_est = 2 
                     where id_emp%s and id_est = 1
                    """, (empleado.idEmpleado,))

          self.conexion.commit()
          self.deconectar()
          return False
     except:
          system("cls")
          print("Error al desasignar empleado")


def ingresar_proyecto(self, proyecto):

def asignar_empleado_proyecto(self, id_proy, id_emp):

def desasignar_empleado_proyecto(self, id_proy, id_emp):

def listar_empleados(self):

def listar_empleados_departamento(self, id_dep):

def consultar_sueldo(self, filtro):
     