from os import system
from Funciones import funciones

class Principal:
    ejecutando = True

    def __init__(self):
        self.ejecutando = True
        self.funciones = funciones()

    def ejecutar_programa(self):
        while self.ejecutando == True:
            try:
                system("cls")
                print("\n ===== MENU PRINCIPAL =====")
                print("1. Ingresar empleado")
                print("2. Desasignar empleado")
                # print("9. Asignar empleado")
                print("3. Ingresar proyecto")
                print("4. Asignar empleado a proyecto")
                print("5. Desasignar empleado de proyecto")
                print("6. Listar")
                print("7. Consultar sueldo")
                print("8. Salir")
                opcion = int(input("-- Digite opcion del menu: "))
                if opcion == 1:
                    self.funciones.ingresarEmpleado()
                elif opcion == 2:
                    self.funciones.desasignarEmpleado()
                # elif opcion == 9:
                #     self.funciones.asignarEmpleado()
                elif opcion == 3:
                    self.funciones.ingresarProyecto()
                elif opcion == 4:
                    self.funciones.asignarEmpleadoProyecto()
                elif opcion == 5:
                    self.funciones.desasignarEmpleadoProyecto()
                elif opcion == 6:
                    self.funciones.listar()
                elif opcion == 7:
                    self.funciones.consultarSueldo()
                elif opcion == 8:
                    print("\n .... PROGRAMA FINALIZADO......")
                    self.ejecutando = False
                else:
                    system("cls")
                    print("Opcion de menu incorrecta")
                    system("pause")
            except ValueError:
                system("cls")
                print("Opcion de menu debe ser nro entero")
                system("pause")


def iniciar_sistema():
    sistema = Principal()
    sistema.ejecutar_programa()

if __name__ == "__main__":
    iniciar_sistema()
