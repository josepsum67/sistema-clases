from DAO import DAO
from Empleado import Empleado
from Proyecto import Proyecto
from os import system
import os

class funciones:
    d = DAO()

    def __init__(self):
        pass

#------------------------------------------------------------------------------------------------------

    def ingresarEmpleado(self):
            while True:
                try:
                    print("-----INGRESAR NUEVO EMPLEADO-----")
                    id_emp = int(input("Ingrese el id del nuevo empleado\n--->"))    
                    if self.d.comprobar_id(id_emp) == True:
                        system("cls")
                        print("Error, el id ingresado ya existe")
                        system("pause")
                    else:
                        system("cls")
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
                        system("cls")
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
                        system("cls")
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
                        system("cls")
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
                    print("-----INGRESAR TELEFONO NUEVO EMPLEADO-----")
                    telefono = input("Ingrese el telefono del empleado:\n--->").strip()
                    if len (telefono) >= 8 and len (telefono) <= 15:
                        system("cls")
                        break
                    else:
                        system("cls")
                        print("Error, el telefono debe tener entre 8 y 15 digitos")
                        system("pause")
                except:
                    system("cls")
                    print("Error al digitar el telefono")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR FECHA DE CONTRATO-----")
                    fecha = input("Ingrese fecha con formato (YYYY-MM-DD)\n--->").strip()
                    if len(fecha) == 10 and fecha[4] == "-" and fecha[7] == "-":
                        system("cls")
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
                        system("cls")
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
                        system("cls")
                        break
                    else:
                        system("cls")
                        print("Error, debe seleccionar un departamento valido")
                        system("pause")
                except ValueError:
                    system("cls")
                    print("Error, debe ingresar un numero")
                    system("pause")

            empleado = Empleado(rut, nombre, correo, telefono, id_emp, salario)
            empleado.fechaContrato = fecha
            empleado.idDepartamento = departamento
            empleado.idEstado = 1
            if self.d.ingresar_empleado(empleado) == True:
                print(f"El empleado {nombre} se almaceno correctamente")
            system("pause")

#------------------------------------------------------------------------------------------------------------------------------

    def desasignarEmpleado(self):
        while True:
            try:
                print("-----DESASIGNAR EMPLEADO -----")
                Empleado = int(input("Ingrese el id del empleado a desasignar:\n--->"))
                if self.d.comprobar_id(Empleado) == False:
                    system("cls")
                    print("Error, el id ingresado no existe ")
                    system("pause")
                else:
                    while True:
                        op = int(input(f"Seguro que quiere desasignar el empleado con el id:{Empleado} 1.si 2.no"))
                        if  op == 1:
                            if self.d.desasignar_empleado(Empleado):
                                    system("cls")
                                    print("Empleado desasignado correctamente")
                                    system("pause")
                                    break
                        elif op == 2:
                            system("cls")
                            print("Empleado no desasignado")
                            system("pause")
                            break
                        else:
                            system("cls")
                            print("escoja una opcion valida")
                            system("pause")
            except ValueError:
                    system("cls")
                    print("Error, Debe ingresar un numero")
                    system("pause") 
            
#------------------------------------------------------------------------------------------------------------------------------

    # def asignarEmpleado(self):
    #     while True:
    #         try:
    #             print("-----ASIGNAR EMPLEADO -----")
    #             id_empleado = int(input("Ingrese el id del empleado a asignar:\n--->"))
    #             if self.d.comprobar_id(id_empleado) == False:
    #                 system("cls")
    #                 print("Error, el id ingresado no existe ")
    #                 system("pause")
    #             else:
    #                 while True:
    #                     op = int(input(f"Seguro que quiere asignar el empleado con el id:{id_empleado} 1.si 2.no"))
    #                     if op == 1:
    #                         if self.d.asignar_empleado(id_empleado):
    #                             system("cls")
    #                             print("Empleado asignado correctamente")
    #                             system("pause")
    #                             return
    #                     elif op == 2:
    #                         system("cls")
    #                         print("Empleado no asignado")
    #                         system("pause")
    #                         return
    #                     else:
    #                         system("cls")
    #                         print("escoja una opcion valida")
    #                         system("pause")
    #         except ValueError:
    #             system("cls")
    #             print("Error, Debe ingresar un numero")
    #             system("pause")

#------------------------------------------------------------------------------------------------------------------------------

    def ingresarProyecto(self):
        try:
            while True:
                try:
                    print("-----INGRESAR PROYECTO-----")
                    id_proyecto = int(input("Ingrese el codigo del proyecto: \n -->"))
                    if id_proyecto >= 1 and id_proyecto <= 500:
                        break
                    else:
                        system("cls")
                        print("Error al ingresar id del proyecto")
                        system("pause")
                except ValueError:
                    system("cls")
                    print("Ingrese un digito valido")
                    system("pause")

            while True:
                try:
                    nombre =  input("Ingrese el nombre del proyecto: \n -->").strip()
                    if len(nombre) >= 1 and len(nombre) <= 50:
                        break
                    else:
                        system("cls")
                        print("Error al ingresar nombre del proyecto")
                        system("pause")
                except:
                    system("cls")
                    print("Error al ingresar nombre del proyecto")
                    system("pause")
            while True:
                try:
                    descripcion = input("Ingrese la descripcion del proyecto: \n -->")
                    if len(descripcion) >= 1 and len(descripcion) <= 100:
                        break
                    else:
                        system("cls")
                        print("Error al ingresar la descripcion del proyecto")
                        system("pause")
                except:
                    system("cls")
                    print("Error al ingresar la descripcion del proyecto")
                    system("pause")

            while True:
                try:
                    print("-----INGRESAR FECHA DE INICIO DEL PROYECTO-----")
                    fecha = input("Ingrese fecha con formato (YYYY-MM-DD)\n--->").strip()
                    if len(fecha) == 10 and fecha[4] == "-" and fecha[7] == "-":
                        break
                    else:
                       system("cls")
                       print("Error al ingresar fecha de inicio del proyecto")
                       system("pause")
                except:
                    system("cls")
                    print("Error al ingresar fecha de inicio del proyecto")
                    system("pause")
            proyecto = Proyecto(id_proyecto, nombre, descripcion, fecha)
            if self.d.ingresar_proyecto(proyecto) == True:
                system("cls")
                print(f"El proyecto {nombre} se ha registrado con exito")
                system("pause")

        except:
            system("cls")
            print("Error al ingresar proyecto")
            system("pause")

#------------------------------------------------------------------------------------------------------------------------------

    def asignarEmpleadoProyecto(self):
        while True:
            try:
                print("\n-----ASIGNAR EMPLEADO A PROYECTO-----")
                empleado = int(input("Ingrese el id del empleado a asignar:\n--->"))
                proyecto = int(input("Ingrese el id del proyecto al cual asignara el empleado:\n--->"))
                if self.d.asignar_empleado_proyecto(empleado,proyecto) == True:
                    system("cls")
                    print("Empleado asignado correctamente al proyecto")
                    system("pause")
                    break
                else:
                    system("cls")
                    print("Verifique los id a asignar")
                    system("pause")
            except ValueError:
                system("cls")
                print("Error, debe ingresar numeros enteros")
                system("pause")        

#------------------------------------------------------------------------------------------------------------------------------

    def desasignarEmpleadoProyecto(self):
            try:
                print("\n-----DESASIGNAR EMPLEADO DEL PROYECTO-----")
                empleado = int(input("Ingrese el id del empleado a desasignar:\n--->"))
                proyecto = int(input("Ingrese el id del proyecto:\n--->"))

                while True:
                    op = int(input(f"¿Seguro que quiere desasignar el empleado con el id: {empleado} del proyecto {proyecto}? 1.Si  2.No\n--->"))
                    if op == 1:
                        if self.d.desasignar_empleado_proyecto(empleado, proyecto):
                            system("cls")
                            print("Empleado desasignado correctamente del proyecto")
                            system("pause")
                        else:
                            system("cls")
                            print("No se pudo desasignar (el empleado o proyecto no existe, o no estaba asignado)")
                            system("pause")
                        break
                    elif op == 2:
                        system("cls")
                        print("Empleado no desasignado del proyecto")
                        system("pause")
                        break
                    else:
                        system("cls")
                        print("Escoja una opcion valida")
                        system("pause")
                    
            except ValueError:
                system("cls")
                print("Error: Debe ingresar un numero entero valido")
                system("pause")
        

                

#------------------------------------------------------------------------------------------------------------------------------

    def listar(self):
        while True:
            try:
                system("cls")
                print("\n-----MENÚ DE LISTADOS-----")
                print("1. Listar empleados")
                print("2. Listar empleados por departamento")
                print("3. Listar gerentes")
                print("4. Listar departamentos")
                print("5. Listar proyectos")
                print("0. Salir")
                op = int(input("Seleccione lo que desea listar:\n--->"))
                system("cls")
                if op == 0:
                    break
                elif op == 1:
                    rs = self.d.listar_empleados()
                    if len(rs) == 0:
                        system("cls")
                        print("No existen datos para listar")
                        system("pause")
                    else:
                        for f in rs:
                            print("-----EMPLEADO-----\n")
                            print(f"ID: {f[0]}")
                            print(f"RUT: {f[1]}")
                            print(f"NOMBRE: {f[2]}")
                            print(f"CORREO: {f[3]}")
                            print(f"TELEFONO: {f[4]}")
                            print(f"FECHA INICIO CONTRATO: {f[5]}")
                            print(f"SALARIO: {f[6]}")
                            print(f"DEPARTAMENTO: {f[7]}")
                            print(f"ESTADO: {f[8]}")
                            system("pause")
                elif op == 2:
                    print("-----LISTA DE EMPLEADOS POR DEPARTAMENTO-----")
                    depto = int(input("Ingresa el id del departamento a listar (1. OPERACIONES 2. TECNOLOGIA \n -->"))
                    system("cls")
                    rs = self.d.listar_empleados_departamento(depto)
                    if len(rs) == 0:
                        system("cls")
                        print("No existen datos para listar")
                        system("pause")
                    else:
                        for f in rs:
                            print("-----LISTA DE EMPLEADOS POR DEPARTAMENTO-----")
                            print(f"ID: {f[0]}")
                            print(f"NOMBRE: {f[1]}")
                            print(f"RUT: {f[2]}")
                            print(f"SALARIO: {f[3]}")
                            system("pause")
                elif op == 3:
                    rs = self.d.listar_gerente()
                    if len(rs) == 0:
                        system("cls")
                        print("No existen datos para listar")
                        system("pause")
                    else:
                        for f in rs:
                            print("-----GERENTE-----\n")
                            print(f"ID: {f[0]}")
                            print(f"RUT: {f[1]}")
                            print(f"NOMBRE: {f[2]}")
                            print(f"CORREO: {f[3]}")
                            print(f"TELEFONO: {f[4]}")
                            print(f"BONO: {f[5]}")
                            print(f"AREA: {f[6]}")
                            system("pause")

                elif op == 4:
                    rs = self.d.listar_departamentos()
                    if len(rs) == 0:
                        system("cls")
                        print("No existen datos para listar")
                        system("pause")
                    else:
                        for f in rs:
                            print("-----LISTA DE DEPARTAMENTOS-----")
                            print(f"ID: {f[0]}")
                            print(f"NOMBRE: {f[1]}")
                            print(f"GERENTE: {f[2]}")
                            print(f"AREA: {f[3]}")
                            system("pause")
                elif op == 5:
                    rs = self.d.listar_proyectos()
                    if len(rs) == 0:
                        system("cls")
                        print("No existen datos para listar")
                        system("pause")
                    else:
                        for f in rs:
                            print("-----LISTA DE PROYECTOS-----")
                            print(f"ID: {f[0]}")
                            print(f"NOMBRE: {f[1]}")
                            print(f"DESCRIPCION: {f[2]}")
                            print(f"FECHA INICIO: {f[3]}")
                            system("pause")
                            
            except ValueError:
                    system("cls")
                    print("Error: Debe ingresar un numero entero valido")
                    system("pause")


    def consultarSueldo(self):
        while True:
            try:
                print("-----CONSULTAR SUELDO-----")
                id = int(input("ingrese id de empleado a consultar\n--->"))
                if self.d.comprobar_id(id) == True:
                    print(f" sueldo: ${self.d.consultar_sueldo(id)[0]}")
                    system("pause")
                    break
                else:
                    system("cls")
                    print("El empleado no existe")
                    system("pause")
            except ValueError:
                    system("cls")
                    print("Debe digitar un id")
                    system("pause")   

            
