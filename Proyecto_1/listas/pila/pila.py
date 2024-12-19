import os
from listas.pila.nodo import Nodo
from clases.solicitud_pila import SolicitudPila

class Pila:
    def __init__(self):
        self.cima = None
        self.tamanio = 0
    
    #LONGITUD DE LA PILA
    def __len__(self):
        return self.tamanio

    #METODOS DE LA PILA
    #1. PUSH: INSERTAR UN ELEMENTO A LA PILA
    def push(self, valor):
        #1. CREAMOS EL NODO
        nuevo = Nodo(valor)
        #2. EL NUEVO NODO VA A TENER APUNTADO HACIA ABAJO LA CIMA
        nuevo.abajo = self.cima
        #3. LA NUEVA CIMA ES AHORA EL NUEVO NODO
        self.cima = nuevo
        #4. INCREMENTAMOS EL TAMAÑO DE LA PILA
        self.tamanio += 1
    
    #2. POP: ELIMINAR EL ELEMENTO DE LA PILA Y RETORNAMOS EL VALOR ELIMINADO
    def pop(self):
        #1. SI LA PILA ESTA VACIA NO SE ELIMINARÁ NADA Y RETORNARÁ NULO
        if self.cima == None:
            return None
        #2. GUARDAMOS EL VALOR DE LA CIMA
        nodo_que_se_elimina = self.cima.valor
        #3. LA NUEVA CIMA VA A SER EL NODO QUE ESTA ABAJO DE LA CIMA
        self.cima = self.cima.abajo
        #4. DISMINUIMOS EL TAMAÑO DE LA PILA
        self.tamanio -= 1
        #5. RETORNAMOS EL VALOR DEL NODO ELIMINADO
        return nodo_que_se_elimina

    #3. PEEK: MUESTRA EL VALOR DE LA CIMA
    def peek(self):
        if self.cima == None:
            return None
        return self.cima.valor
    
    #4. ISEMPTY: VERIFICA SI LA PILA ESTA VACIA
    def isEmpty(self):
        return self.cima == None
    
    #5. MOSTRAR Y RECORRER LA PILA
    def mostrar(self):
        if self.isEmpty():
            print("La pila está vacía")
            return
        
        actual = self.cima
        while actual != None:
            print(actual.valor)
            actual = actual.abajo
    
    #6. GRAFICAR
    def graficar(self):
        codigodot = ''
        codigodot += '''digraph G {
        rankdir=TB;  // Orientación de arriba hacia abajo
        node[shape=record];
        '''

        # Crear nodos con los atributos del objeto en vertical
        actual = self.cima
        contador_nodos = 0
        while actual is not None:
            solicitud = actual.valor  # Asegúrate de que es un objeto SolicitudPila
            if isinstance(solicitud, SolicitudPila):  # Verificar el tipo
                codigodot += (
                    f'nodo{contador_nodos}[label="'
                    f'ID Solicitud: {solicitud.id}\\n'
                    f'Ruta XML: {os.path.basename(solicitud.ruta_xml)}"];\n'  # Solo el nombre del archivo
                )
            else:
                codigodot += f'nodo{contador_nodos}[label="Valor: {str(solicitud)}"];\n'

            actual = actual.abajo
            contador_nodos += 1

        # Crear enlaces entre los nodos de la pila
        for i in range(contador_nodos - 1):
            codigodot += f'nodo{i} -> nodo{i+1};\n'

        # Cerrar el código DOT
        codigodot += '}'

        # Crear la carpeta Reportes si no existe
        if not os.path.exists("Reportes"):
            os.makedirs("Reportes")

        # Rutas de salida
        ruta_imagen = "Reportes/pila.png"
        ruta_dot = "Reportes/pila.dot"

        # Guardar archivo .dot
        with open(ruta_dot, 'w', encoding='utf-8') as archivo:
            archivo.write(codigodot)

        # Generar imagen PNG
        comando = f'dot -Tpng \"{ruta_dot}\" -o \"{ruta_imagen}\"'
        os.system(comando)

        # Abrir la imagen generada
        ruta_absoluta = os.path.abspath(ruta_imagen)
        os.startfile(ruta_absoluta)
        print(f"Gráfica de la pila generada en: {ruta_absoluta}")