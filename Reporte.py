from datetime import datetime

class Reporte:
    titulo = ""
    fechaGeneracion = ""
    datos = []

    def __init__(self, titulo):
        self.titulo = titulo
        self.fechaGeneracion = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.datos = []
