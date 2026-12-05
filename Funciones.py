from DAO import DAO
from Empleado import Empleado
from os import system
import os

class funciones:
    d = DAO()

    def __init__(self):
        pass

#------------------------------------------------------------------------------------------------------

    def ingresarEmpleado(self):
        try:
            while True:
                try:
                    print("-----INGRESAR NUEVO EMPLEADO-----")
                    id_emp = int(input("Igrese id del nuevo empleado\n--->"))    
                    if self.d.comprobar_id(id_emp) == True:
                        system("cls")
                        print("Error, el id ingresado ya existe")
                        system("pause")
                    else:
                        break
                except ValueError:
                    system("cls")
                    print("ingrese un id valido")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR RUT NUEVO EMPLEADO-----") 
                    rut = input("Ingrese RUT solo con guion(ejemplo 12345678-5): \n--->").strip()
                    if "-" in rut and len(rut) >= 9 and len(rut) <= 11:
                        break
                    else:
                        system("cls")
                        print("\n RUT invalido,ingrese nuevamente")
                        system("pause")
                except:
                    system("cls")
                    print("Error al ingresar rut del empleado")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR NOMBRE NUEVO EMPLEADO-----")
                    nombre = input("Ingrese nombre del empleado: \n--->")
                    if len(nombre) >=1 and len (nombre) <=50:
                        break
                    else:
                        system("cls")
                        print("Error, el nombre debe tener un minimo de 1 caracter y un maximo de 50")
                        system("pause")
                except:
                    system("cls")
                    print("Error al ingresar el nombre")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR CORREO NUEVO EMPLEADO-----")
                    correo = input("Ingrese correo de la persona\n--->").strip()
                    if "@" in correo and "." in correo and len(correo) >=5 and len(correo)<=50: 
                        break
                    else:
                        system("cls")
                        print("error al digitar el correo")
                        system("pause")
                except:
                    system("cls")
                    print("error, datos invalidos")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR NUMERO NUEVO EMPLEADO-----")
                    numero = input("Ingrese el numero del empleado:\n--->").strip()
                    if len (numero) >= 8 and len (numero) <= 15:
                        break
                    else:
                        system("cls")
                        print("Error, el numero debe tener entre 8 y 15 digitos")
                        system("pause")
                except:
                    system("cls")
                    print("Error al digitar el numero")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR FECHA DE CONTRATO-----")
                    fecha = input("Ingrese fecha con formato (YYYY-MM-DD)").strip()
                    if len(fecha) == 10 and fecha[4] == "-" and fecha[7] == "-":
                        break
                    else:
                        system("cls")
                        print("Error, ingrese la fecha con el formato solicitado")
                        system("pause")
                except:
                    system("cls")
                    print("Error al digitar la fecha")
                    system("pause")
                    
            while True:
                try:
                    print("-----INGRESAR SALARIO NUEVO EMPLEADO-----")
                    salario = int(input("Ingrese salario del empleado\n--->"))
                    if salario > 0:
                        break
                    else:
                        system("cls")
                        print("Error, debe ingresar un valor mayor a 0")
                        system("pause")
                except:
                    system("cls")
                    print("Error al digitar el sueldo")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR DEPARTAMENTO NUEVO EMPLEADO-----")
                    departamento = int(input("Ingrese departamento del empleado: 1.OPERACIONES 2.TECNOLOGIA\n--->"))
                    if departamento ==1 or departamento ==2:
                        break
                    else:
                        system("cls")
                        print("Error, debe seleccionar un departamento valido")
                        system("pause")
                except ValueError:
                    system("cls")
                    print("Error, debe ingresar un numero")
                    system("pause")

            empleado = Empleado(rut, nombre, correo, telefono, id_empleado, salario)
            empleado.fechaContrato = fecha
            empleado.idDepartamento = departamento
            empleado.idEstado = 1
            if self.d.ingresar_empleado(empleado) == True:
                print(f"El empleado {nombre} se almaceno correctamente")
            system("pause")
        except:
            system("cls")
            print("Error en la funcion de ingresar empleado")
            system("pause")

    def desasignarEmpleado(self):
        pass    

    def ingresarProyecto(self):
        pass

    def asignarEmpleadoProyecto(self):
        pass    

    def desasignarEmpleadoProyecto(self):
        pass

    def listar(self):
        pass

    def consultarSueldo(self):
        pass
            