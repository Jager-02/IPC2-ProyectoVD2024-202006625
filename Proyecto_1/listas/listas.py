from listas.cola.cola import Cola
from listas.lista_doble.listaDoble import ListaDoble
from listas.lista_simple.listaSimple import ListaSimple

listaSolicitantes = ListaDoble()
listaArtistas = ListaSimple()
colaSolicitantes = Cola()
id_logueado = None

def set_id_logueado(nuevo_id):
    """Actualiza el valor global de ID logueado."""
    global id_logueado
    id_logueado = nuevo_id

def get_id_logueado():
    """Obtiene el valor global de ID logueado."""
    return id_logueado