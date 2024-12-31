from biblioteca.recurso import Recurso

class Libro(Recurso):
    def __init__(self, nombre, autor, año, genero, numero_paginas, disponibilidad=True):
        super().__init__(nombre, autor, año, disponibilidad)
        self.genero = genero
        self.numero_paginas = numero_paginas

    def __str__(self):
        return f"Libro:\n{super().__str__()}Género: {self.genero}\nPáginas: {self.numero_paginas}\n"
