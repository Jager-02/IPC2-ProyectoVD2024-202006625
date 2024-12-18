from listas.lista_simple_circular.listaCircular import ListaCircular

class Artista:
    def __init__(self, id, password, nombre, correo, telefono, especialidades, notasAdicionales):
        self.id = id
        self.password = password
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.especialidades = especialidades
        self.notasAdicionales = notasAdicionales
        self.procesadas = ListaCircular()
        
    def __str__(self):
        return f"ID: {self.id}\nNombre: {self.nombre}\nCorreo: {self.correo}\nTelefono: {self.telefono}\nEspecialidades: {self.especialidades}\nNotas Adicionales: {self.notasAdicionales}\nProcesadas: {self.procesadas}"
    
    def insertarProcesada(self, valor):
        self.procesadas.insertar(valor)