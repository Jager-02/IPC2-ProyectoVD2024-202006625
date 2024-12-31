import os
from listas.lista_simple.nodo import Nodo

class ListaSimple:
    def __init__(self):
        self.primero = None
        self.tamanio = 0
    
    #len(lista)
    def __len__(self):
        return self.tamanio
    
    # INSERTAR -> AL FINAL DE LA LISTA
    def insertar(self, valor):

        #VALIDAR QUE YA EXISTE UN USUARIO
        if self.validarExiste(valor.id) == True:
            return

        # CREAR EL NODO
        nuevo = Nodo(valor)
        # VERIFICAMOS SI LA LISTA ESTA VACIA
        if self.primero == None:
            self.primero = nuevo
        # SI LA LISTA NO ESTA VACIA
        else:
            actual = self.primero
            while actual != None:
                if actual.siguiente == None:
                    actual.siguiente = nuevo
                    break
                actual = actual.siguiente
        self.tamanio+=1

    def imprimirLista(self):
        actual = self.primero
        while actual != None:
            print(str(actual.valor))
            actual = actual.siguiente
    
    def obtenerUsuario(self,id):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id:
                return actual.valor
            actual = actual.siguiente
        return None

    def loginUsuario(self, id, pwd):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id and actual.valor.password == pwd:
                return True
            actual = actual.siguiente
        return False

    def validarExiste(self,id):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id:
                return True
            actual = actual.siguiente
        return False

    def graficar(self, ruta_imagen):
        codigo_dot = '''
        digraph G {
        rankdir=LR;  // Orientación de izquierda a derecha
        node[shape=record, height=.1]
        charset="UTF-8";
        '''

        # Crear los nodos con atributos en vertical
        actual = self.primero
        contador_nodos = 1
        while actual is not None:
            valor = actual.valor  # Objeto Artista
            codigo_dot += (
                f'nodo{contador_nodos}[label="ID: {valor.id}\\n'
                f'Nombre: {valor.nombre}\\n'
                f'Correo: {valor.correo}\\n'
                f'Teléfono: {valor.telefono}\\n'
                f'Especialidades: {valor.especialidades}\\n'
                f'Notas: {valor.notasAdicionales}"];\n'
            )
            contador_nodos += 1
            actual = actual.siguiente

        # Crear los enlaces
        actual = self.primero
        contador_nodos = 1
        while actual.siguiente is not None:
            codigo_dot += f'nodo{contador_nodos} -> nodo{contador_nodos+1};\n'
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

    def insertarProcesados(self,id,procesado):
        actual = self.primero
        while actual != None:
            if actual.valor.id == id:
                actual.valor.procesadas.insertar(procesado)
                break
            actual = actual.siguiente