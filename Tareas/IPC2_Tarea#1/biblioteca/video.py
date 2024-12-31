from biblioteca.recurso import Recurso

class Video(Recurso):
    def __init__(self, nombre, autor, anio, duracion, formato, disponibilidad=True):
        super().__init__(nombre, autor, anio, disponibilidad)
        self.duracion = duracion
        self.formato = formato

    def __str__(self):
        return f"Video:\n{super().__str__()}Duración: {self.duracion}\nFormato: {self.formato}\n"