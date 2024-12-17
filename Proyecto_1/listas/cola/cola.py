import os
from listas.cola.nodo import Nodo

class Cola:
    def __init__(self):
        self.primero = None
        self.tamanio = 0

    def __len__(self):
        return self.tamanio
    
    # Metodos de cola
    #1. Enqueue: Insertar un valor a la cola
    def enqueque(self, valor):
        #1. Creamos un nuevo nodo
        nuevo = Nodo(valor)
        #2. Si la cola esta vacia, el nuevo nodo es el primero
        if self.primero == None:
            self.primero = nuevo
        else:
            #3. Si la cola no esta vacia, el nuevo nodo se coloca al final de la cola
            actual = self.primero
            while actual != None:
                #Si el siguiente del nodo es nulo, ahi se inserta 
                if actual.siguiente == None:
                    actual.siguiente = nuevo
                    break
                actual = actual.siguiente
        self.tamanio += 1

    #2. Dequeue: Eliminar el primero de la cola
    def dequeue(self):
        #si la cola esta vacia, no se puede eliminar nada
        if self.primero == None:
            return None
        
        #Si la cola tiene uno o mas elementos
        #Guardamnos el valor que se va a eliminar
        valor_eliminado = self.primero.valor
        #Actualizamos el primero nodo
        self.primero = self.primero.siguiente
        #Actualizamos el tamanio de la cola
        self.tamanio -= 1
        #Retornamos el valor eliminado
        return valor_eliminado
    
    #3. verPrimero: Retorna el primero de la cola
    def verPrimero(self):
        if self.primero == None:
            return None
        return self.primero.valor
    
    #4. isEmpty: Retorna True si la cola esta vacia
    def isEmpty(self):
        return self.primero == None
    
    #5. Graficar
    def graficar(self):
        codigodot = ''
        codigodot += '''digraph G {
        rankdir="LR";
        label ="Cola";
        node[shape=box];
        '''

        contador = 0
        # Creamos los nodos
        actual = self.primero
        while actual != None:
            codigodot += 'nodo'+str(contador)+'[label=\"'+str(actual.valor)+'\"];\n'
            contador += 1
            actual = actual.siguiente

        # Creamos los enlaces
        contador = 0
        actual = self.primero
        while actual.siguiente != None:
            codigodot += 'nodo'+str(contador)+'->nodo'+str(contador+1)+';\n'
            contador += 1
            actual = actual.siguiente

        codigodot += '}'

        #Crear el archivo dot
        ruta_dot = 'reportesdot/cola.dot'
        archivo = open(ruta_dot, 'w') 
        archivo.write(codigodot)
        archivo.close()

        #Generar la imagen
        ruta_imagen = 'reportes/cola.svg'
        comando = 'dot -Tsvg '+ruta_dot+' -o '+ruta_imagen
        os.system(comando)

        #Abrir la imagen
        ruta2 = os.path.abspath(ruta_imagen)
        os.startfile(ruta2) 