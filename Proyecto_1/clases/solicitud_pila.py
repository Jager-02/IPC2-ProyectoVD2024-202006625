class SolicitudPila:
    def __init__(self, id, ruta_xml):
        self.id = id
        self.ruta_xml = ruta_xml

    def __str__(self):
        return f"Solicitud de {self.id} con ruta {self.ruta_xml}"