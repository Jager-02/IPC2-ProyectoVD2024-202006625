from nodo import Nodo

class ListaSimple:
    def __init__(self):
        self.primero = None
        self.tamanio = 0

    def __len__(self):
        return self.tamanio
    
    def insertar(self, dato):
        nuevo = Nodo(dato)
        if self.primero is None:
            self.primero = nuevo
        else:
            actual = self.primero
            while actual != None:
                if actual.siguiente is None:
                    actual.siguiente = nuevo
                    break
                actual = actual.siguiente
        self.tamanio += 1

    def eliminar(self, dato):
        actual = self.primero
        anterior = None
        while actual and actual.dato != dato:
            anterior = actual
            actual = actual.siguiente
        if anterior is None:
            self.primero = actual.siguiente
        elif actual:
            anterior.siguiente = actual.siguiente
        self.tamanio -= 1