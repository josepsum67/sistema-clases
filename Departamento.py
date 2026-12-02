class Departamento:
    idDepartamento = 0
    nombre = ""
    idGerente = 0

    def __init__(self, id_depto, nombre, id_gerente):
        self.idDepartamento = id_depto
        self.nombre = nombre
        self.idGerente = id_gerente 