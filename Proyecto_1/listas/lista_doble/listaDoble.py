import os
from listas.lista_doble.nodo import Nodo

class ListaDoble:
    def __init__(self):
        self.primero = None
        self.ultimo = None
        self.tamanio = 0
    
    def __len__(self):
        return self.tamanio

    #INSERCION AL FINAL DE LA LISTA
    def insertar(self, valor):
        #CREAMOS EL NODO
        nuevo = Nodo(valor)
        #VERIFICAMOS SI LA LISTA ESTA VACIA
        if self.primero == None and self.ultimo == None:
            self.primero = nuevo
            self.ultimo = nuevo
        # SI LA LISTA NO ESTA VACIA
        else:
            self.ultimo.siguiente = nuevo
            nuevo.anterior = self.ultimo
            self.ultimo = nuevo
        #AUMENTAMOS EL CONTADOR DE TAMAÑO DE LA LISTA
        self.tamanio += 1
    
    def imprimirListaHaciaAdelante(self):
        actual = self.primero
        while actual != None:
            print(str(actual.valor))
            actual = actual.siguiente
    
    def imprimirListaHaciaAtras(self):
        actual = self.ultimo
        while actual != None:
            print(str(actual.valor))
            actual = actual.anterior
    
    def buscar(self, id):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id:
                return actual.valor
            actual = actual.siguiente
        return None
    
    def login(self, id,pwd):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id and actual.valor.password == pwd:
                return True
            actual = actual.siguiente
        return False

    def graficar(self, ruta_imagen):
        codigo_dot = '''
        digraph G {
        rankdir=LR;  // Orden de izquierda a derecha
        node[shape=record, height=.1]
        charset="UTF-8";
        '''

        # Crear los nodos con atributos en vertical
        actual = self.primero
        contador_nodos = 1
        while actual is not None:
            valor = actual.valor  # Objeto Solicitante
            codigo_dot += (
                f'nodo{contador_nodos}[label="ID: {valor.id}\\n'
                f'Nombre: {valor.nombre}\\n'
                f'Correo: {valor.correo}\\n'
                f'Teléfono: {valor.telefono}\\n'
                f'Dirección: {valor.direccion}"];\n'
            )
            contador_nodos += 1
            actual = actual.siguiente

        # Crear los enlaces
        actual = self.primero
        contador_nodos = 1
        while actual.siguiente is not None:
            codigo_dot += f'nodo{contador_nodos} -> nodo{contador_nodos+1};\n'
            codigo_dot += f'nodo{contador_nodos+1} -> nodo{contador_nodos};\n'
            contador_nodos += 1
            actual = actual.siguiente

        codigo_dot += '}'

        # Guardar archivo .dot
        ruta_dot = ruta_imagen.replace(".png", ".dot")
        with open(ruta_dot, 'w', encoding='utf-8') as archivo:
            archivo.write(codigo_dot)

        # Generar imagen PNG
        comando = f'dot -Tpng "{ruta_dot}" -o "{ruta_imagen}"'
        os.system(comando)

    def insertaraPilaUsuario(self,id, valor):
        actual = self.primero
        while actual != None:
            print(f"Revisando usuario con ID {actual.valor.id}") # Debug
            if actual.valor.id == id:
                actual.valor.pushPila(valor)
                print(f"Elemento agregado a la pila del usuario {id}.")
                print("Contenido actual de la pila.")
                actual.valor.pila.mostrar()
                break
            actual = actual.siguiente
        print(f"No se encontró el usuario con ID {id}.")
    
    def sacardePilaUsuario(self,id):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id:
                if actual.valor.pila.isEmpty():
                    return None
                else:
                    return actual.valor.popPila()
            actual = actual.siguiente
    
    def insertarImagenUsuario(self,id,imagen):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id:
                actual.valor.insertarImagen(imagen)
                break
            actual = actual.siguiente

    def obtenerPilaUsuario(self, id):
        actual = self.primero
        while actual:
            if actual.valor.id == id:
                return actual.valor.pila
            actual = actual.siguiente
        return None