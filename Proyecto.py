class Proyecto:
    id_proyecto = 0
    nombre = ""
    descripcion = ""
    fecha_inicio = ""

    def __init__(self, id_proy, nombre, desc, fecha):
        self.id_proyecto = id_proy
        self.nombre = nombre 
        self.descripcion = desc
        self.fecha_inicio = fecha
        