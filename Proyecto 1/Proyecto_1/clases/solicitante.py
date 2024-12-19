from listas.pila.pila import Pila 
from listas.lista_doble_circular.listaDobleCircular import ListaDobleCircular

class Solicitante:
    def __init__(self, id, password, nombre, correo, telefono, direccion):
        self.id = id
        self.password = password
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono
        self.direccion = direccion
        self.imagenes = ListaDobleCircular()
        self.pila = Pila()

    def __str__(self):
        return f"ID: {self.id}\nNombre: {self.nombre}\nCorreo: {self.correo}\nTelefono: {self.telefono}\nDireccion: {self.direccion}\nProcesadas: {self.procesadas}"
        
    def pushPila(self, valor):
        self.pila.push(valor)

    def popPila(self):
        return self.pila.pop()
    
    def insertarImagen(self, imagen):
        self.imagenes.insertar(imagen)