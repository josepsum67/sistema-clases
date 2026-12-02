class Proyecto:
    idProyecto = 0
    nombre = ""
    descripcion = ""
    fechaInicio = ""

    def __init__(self, id_proy, nombre, desc, fecha):
        self.idProyecto = id_proy
        self.nombre = nombre 
        self.descripcion = desc
        self.fechaInicio = fecha
        