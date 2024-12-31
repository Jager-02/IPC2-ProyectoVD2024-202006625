class Recurso:
    def __init__(self, nombre, autor, anio, disponibilidad=True):
        self.nombre = nombre
        self.autor = autor
        self.anio = anio
        self.disponibilidad = disponibilidad

    def __str__(self):
        estado = "Disponible" if self.disponibilidad else "No disponible"
        return f"Nombre: {self.nombre}\nAutor: {self.autor}\nAño: {self.anio}\nEstado: {estado}\n"

