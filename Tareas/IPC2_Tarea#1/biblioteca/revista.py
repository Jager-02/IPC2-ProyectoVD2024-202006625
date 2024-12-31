from biblioteca.recurso import Recurso

class Revista(Recurso):
    def __init__(self, nombre, autor, año, frecuencia_publicacion, disponibilidad=True):
        super().__init__(nombre, autor, año, disponibilidad)
        self.frecuencia_publicacion = frecuencia_publicacion

    def __str__(self):
        return f"Revista:\n{super().__str__()}Frecuencia de publicación: {self.frecuencia_publicacion}\n"