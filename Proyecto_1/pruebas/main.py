import xml.etree.ElementTree as ET
import re
from lista_doble import ListaDoble

# Inicialización de la lista doblemente enlazada
solicitantes = ListaDoble()

def cargar_solicitantes_desde_xml(ruta_archivo):
    try:
        # Parsear el archivo XML
        tree = ET.parse(ruta_archivo)
        root = tree.getroot()

        for solicitante in root.findall('solicitante'):
            id_solicitante = solicitante.get('id')
            pwd = solicitante.get('pwd')
            nombre = solicitante.find('NombreCompleto').text
            correo = solicitante.find('CorreoElectronico').text
            telefono = solicitante.find('NumeroTelefono').text
            direccion = solicitante.find('Direccion').text

            # Validaciones
            if not validar_id(id_solicitante):
                print(f"ID inválido o duplicado: {id_solicitante}")
                continue
            if not validar_correo(correo):
                print(f"Correo inválido: {correo}")
                continue
            if not validar_telefono(telefono):
                print(f"Teléfono inválido: {telefono}")
                continue

            # Crear un nodo e insertar en la lista doblemente enlazada
            solicitantes.agregar_final({
                "Id": id_solicitante,
                "Pwd": pwd,
                "Nombre": nombre,
                "Correo": correo,
                "Telefono": telefono,
                "Direccion": direccion
            })

        print("Carga de solicitantes completada.")
    except ET.ParseError as e:
        print(f"Error al parsear el archivo XML: {e}")
    except FileNotFoundError:
        print("Archivo no encontrado.")

def validar_id(id_verificar):
    # Validar que el ID comience con IPC- y sea único
    if not id_verificar.startswith("IPC-"):
        return False
    actual = solicitantes.primero
    while actual:
        if actual.dato["Id"] == id_verificar:
            return False
        actual = actual.siguiente
    return True

def validar_correo(correo):
    # Validar formato de correo electrónico
    regex = r'^[a-zA-Z0-9._%+-ñÑáéíóúÁÉÍÓÚ]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(regex, correo) is not None

def validar_telefono(telefono):
    # Validar que el teléfono tenga 8 dígitos y sean todos números
    return telefono.isdigit() and len(telefono) == 8

# Ejemplo de uso
cargar_solicitantes_desde_xml("pruebas\solicitantes.xml")


