from nodo import Nodo

class ListaDoble:
    def __init__(self):
        self.primero = None
        self.ultimo = None

    def vacia(self):
        return self.primero == None
    
    def agregar_final(self, dato):
        if self.vacia():
            self.primero = self.ultimo = Nodo(dato)
        else:
            aux = self.ultimo
            self.ultimo = aux.siguiente = Nodo(dato)
            self.ultimo.anterior = aux

    def agregar_inicio(self, dato):
        if self.vacia():
            self.primero = self.ultimo = Nodo(dato)
        else:
            aux = Nodo(dato)
            aux.siguiente = self.primero
            self.primero.anterior = aux
            self.primero = aux

    def recorrer_inicio(self):
        aux = self.primero
        while aux:
            print(aux)
            aux = aux.siguiente

    def recorrer_fin(self):
        aux = self.ultimo
        while aux:
            print(aux)
            aux = aux.anterior

    def eliminar_inicio(self):
        if self.vacia():
            print('Lista vacía')
        elif self.primero.siguiente == None:
            self.primero = self.ultimo = None
        else:
            self.primero = self.primero.siguiente
            self.primero.anterior = None

    def eliminar_final(self):
        if self.vacia():
            print('Lista vacía')
        elif self.primero.siguiente == None:
            self.primero = self.ultimo = None
        else:
            self.ultimo = self.ultimo.anterior
            self.ultimo.siguiente = None

    def buscar(self, dato):
        aux = self.primero
        while aux:
            if aux.dato == dato:
                return True
            aux = aux.siguiente
        return False

    def eliminar(self, dato):
        if self.vacia():
            print('Lista vacía')
        elif self.primero.siguiente == None:
            self.primero = self.ultimo = None
        elif self.primero.dato == dato:
            self.eliminar_inicio()
        elif self.ultimo.dato == dato:
            self.eliminar_final()
        else:
            aux = self.primero
            while aux:
                if aux.dato == dato:
                    aux.anterior.siguiente = aux.siguiente
                    aux.siguiente.anterior = aux.anterior
                    break
                aux = aux.siguiente
        
    def imprimir(self):
        aux = self.primero
        while aux:
            print(aux.dato)
            aux = aux.siguiente
            
    