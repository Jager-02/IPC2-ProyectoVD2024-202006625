from listas.lista_doble.listaDoble import ListaDoble

class Solicitante:
    def __init__(self, id, password, nombre, correo, telefono, direccion):
        self.id = id
        self.password = password
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion
        self.procesadas = ListaDoble()

    def __str__(self):
        return f"ID: {self.id}\nNombre: {self.nombre}\nCorreo: {self.correo}\nTelefono: {self.telefono}\nDireccion: {self.direccion}\nProcesadas: {self.procesadas}"
    
    def insertarProcesada(self, valor):
        self.procesadas.insertar(valor)