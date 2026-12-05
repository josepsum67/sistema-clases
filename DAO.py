from os import system
import pymysql

class DAO:
    conexion = None

    def __init__(self):
         self.conexion = None
         

    def conectar(self):
         self.conexion = pymysql.connect(
              host = "localhost",
              user = "root",
              password = "",
              database = "ecotech" 
         )
         self.cursor = self.conexion.cursor()

    def desconectar(self):
         self.conexion.close()

#--------------------------------------------------------------

def comprobar_id(self, empleado):
    try:
        sql = "select id_emp from empleados where id_emp = %s"
        self.conectar()
        self.cursor.execute(sql, (empleado.idEmpleado,))
        rs = self.cursor.fetchone()
        self.desconectar()

        if rs is None:
             return False
        else:
             return True
    except:
         system("cls")  
         print("Error en el select de la comprobacion de ID")
         system("pause")
         return False

#--------------------------------------------------------------

def comprobar_nombre(self, empleado):
        try:
            sql = "select nom_emp from empleados where nom_emp = %s"
            self.conectar()
            self.cursor.execute(sql, (empleado.nombre,))
            rs = self.cursor.fetchone()
            self.desconectar()
            if rs is None:
                return False
            else:
                return True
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
            self.cursor.execute("select id_dep from departamentos where id_dep = %s", (empleado.idDepartamento,))
            if self.cursor.fetchone() is None:
                print("El departamento no existe")
                self.desconectar()
                return False
            sql = """
               insert into empleados 
               (id_emp, rut_emp, nom_emp, cor_emp, tel_emp, fec_emp, sal_emp, id_dep, id_est) 
               values (%s, %s, %s, %s, %s, %s, %s, %s
               """
            valores = (empleado.idEmpleado, empleado.get_rut(), empleado.nombre, empleado.get_correo, empleado.telefono, empleado.fechaContrato, int(empleado.get_salario()), empleado.idDepartamento, empleado.idEstado)
            self.cursor.execute(sql, valores)
            self.conexion.commit()
            self.deconectar()
            return False
        except:
            system("cls")
            print("Error en insert de empleado")
            system("pause")
            return False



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
                    where id_emp = %s
                    """, (empleado.idEmpleado,))
          self.cursor.execute("""
                    update asignaciones 
                    set id_est = 2 
                    where id_emp = %s and id_est = 1
                    """, (empleado.idEmpleado,))

          self.conexion.commit()
          self.deconectar()
          return True
     except:
          system("cls")
          print("Error al desasignar empleado")
          system("pause")
          return False

#--------------------------------------------------------------

def ingresar_proyecto(self, proyecto):
     try:
          self.conectar()
          self.cursor.execute("""
                    select id_pro
                    from proyectos
                    where id_pro = %s
                    """, (proyecto.idProyecto,))

          if self.cursor.fetchone() is not None:
               print(f"El codigo {proyecto.idProyecto} ya existe!!!")
               self.desconectar()
               return False

          sql = "select into proyectos (id_pro, nom_pro, des_pro, fec_pro) values (%s, %s, %s, %s)"
          valores = (proyecto.idProyecto, proyecto.nombre, proyecto.descripcion, proyecto,fechaInicio)
          self.cursor.execute(sql, valores)
          self.conexion.commit()
          self.desconectar
          return False
            
     except:
          system("cls")
          print("Error en insert de proyecto!!!")
          system("pause")
          return False

#-------------------------------------------------------------- 

def asignar_empleado_proyecto(self, id_proy, id_emp):
    try:
         self.conectar()
         self.cursor.exectute("""
                    select id_emp
                    from empleados
                    where id_emp=%s and id_est=1 
                    """, (id_emp))

         if self.cursor.fetchone() is None:
              print("El empleado no existe o esta inactivo")
              self.desconectar
              return False

         self.cursor.execute("""
                    select id_pro
                    from proyectos
                    where id_pro = %s
                    """, (id_proy))
         if self.cursor.fetchone() is None:
              print("El proyecto no existe!!!")
              self.desconectar()
              return False
         self.cursor.execute("""
                    select id_asi
                    from asiganaciones
                    where id_emp = %s and id_pro = %s
                    """, (id_emp, id_proy))
         if self.cursor.fetchone() is not None:
              print("El empleado ya esta asignado al proyecto")
              self.desconectar()
              return False
         sql = """insert into asignaciones (id_emp, id_pro, id_est) values(%s, %s, 1)"""
         self.cursor.execute(sql, (id_emp, id_proy))
         self.conexion.commit()
         self.desconectar()
         return False
    except:
         system("cls")
         print("Error al asignar empleado a este proyecto!!!")
         system("pause")
         return False
    

#--------------------------------------------------------------

def desasignar_empleado_proyecto(self, id_proy, id_emp):
     try:
          sql = """select asignaciones 
          set id_est= 2 
          where id_emp = %s and id_pro = %s and id_est = %s
          """
          self.conectar()
          self.cursor.execute(sql, (id_emp, id_proy))
          if self.cursor.rowcount == 0:
               print("El empleado no esta asignado a este proyecto!!!")
               self.desconectar()
               return False
          self.conexion.commit()
          self.desconectar()
          return False

     except:
          system("cls")
          print("Error al desasignar empleado del pryecto!!!")
          system("pause")
          return False

#--------------------------------------------------------------

def listar_empleados(self):
     try:
          sql = """
          select e._id_emp, e.rut_emp, e.nom_emp, e.cor_emp, e.tel_emp, e.fec_emp, e.sal_emp, d.nom_dep, e.id_est, es._nom_est, e.id_dep
          from empleados e
          inner join departamentos d on e.id_dep = d.id_dep
          inner join estados es on e.id_est = es.id_est
          where e.id_est = 1 
          """
          self.conectar()
          self.cursor.execute(sql)
          rs = self.cursor.fetchall()
          self.deconectar()
          return  rs
     except:
          system("cls")
          print("Error en el select de la lisata empleado")
          system("pause")
          return []
#--------------------------------------------------------------

def listar_empleados_departamento(self, id_depto):
     try:
          sql = """"
          select id_emp, nom_emp, rut_emp, sal_emp 
          from empleados
          where id_dep = %s and id_est = 1
          """
          self.conectar()
          self.cursor.execute(sql, (id_depto))
          rs = self.cursor.fetchall()
          self.desconectar()
          return rs
     except:
          system("cls")
          print("Error al listar empleados del departamento")
          system("pause")
          return []
     
# #--------------------------------------------------------------

def listar_gerente(self):
     try:
          sql = """"
          select id_ger, rut_ger, nom_ger, cor_ger, tel_ger, bon_ger, are_ger
          from gerentes
          """
          self.conectar()
          self.cursor.execute(sql)
          rs = self.cursor.fetchall()
          self.desconectar()
          return rs
     except:
          system("cls")
          print("Error al listar gerente")
          system("pause")
          return []
     
# ----------------------------------------------------------------

def listar_departamentos(self):
     try:
          sql = """"
          select d.id_pro, d.nom_dep, g.nom_ger, g.are_ger
          from departamentos d
          inner join gerentes g on d.id_gger = g.id_ger
          """
          self.conectar()
          self.cursor.execute(sql)
          rs = self.cursor.fetchall()
          self.desconectar()
          return rs
     except:
          system("cls")
          print("Error al listar departamentos")
          system("pause")
          return []

# ----------------------------------------------------------------

def listar_proyectos(self):
     try:
          sql = """"
          select d.id_dep, d.nom_dep, g.nom_ger, g.are_ger 
          from departamentos d
          inner join gerentes g on d.id_ger = g.id_ger
          """
          self.conectar()
          self.cursor.execute(sql)
          rs = self.cursor.fetchall()
          self.desconectar()
          return rs
     except:
          system("cls")
          print("Error al listar proyectos")
          system("pause")
          return []

# ----------------------------------------------------------------

def listar_estados(self):
     try:
          sql = """"
          select id_est, nom_est 
          from estados e
          """
          self.conectar()
          self.cursor.execute(sql)
          rs = self.cursor.fetchall()
          self.desconectar()
          return rs
     except:
          system("cls")
          print("Erro al listar estados")
          system("pause")
          return []

#--------------------------------------------------------------

def consultar_sueldo(self, id_empleado):
     try:
          sql = """
          select sal_emp
          from empleados 
          where id_emp = %s
          """
          self.conectar()
          self.cursor.execute(sql, (id_empleado))
          rs = self.cursor.fetchone()
          self.desconectar()
          return rs
     except:
          system("cls")
          print("Error al consultar sueldo")
          system("pause")
          return None

#--------------------------------------------------------------



