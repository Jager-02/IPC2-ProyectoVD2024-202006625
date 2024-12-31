import tkinter as tk
from tkinter import messagebox
from listas.listas import get_id_logueado
from listas.listas import listaSolicitantes
from clases.solicitante import Solicitante
from listas.matrizDispersa.matrizDispersa import MatrizDispersa
from clases.imagen import Imagen  # Import the Imagen class
import xml.etree.ElementTree as ET
import os

solicitante_seleccionado = None
imagen_seleccionada = None

def ver_imagenes_solicitadas():
    ventana_solicitudes = tk.Toplevel()
    ventana_solicitudes.title("Imágenes Solicitadas")
    ventana_solicitudes.geometry("400x400")

    lista_solicitudes = tk.Listbox(ventana_solicitudes, width=50, height=20)
    lista_solicitudes.pack(pady=20)

    scrollbar = tk.Scrollbar(ventana_solicitudes, orient="vertical", command=lista_solicitudes.yview)
    scrollbar.pack(side="right", fill="y")
    lista_solicitudes.config(yscrollcommand=scrollbar.set)

    # Botón para aceptar
    btn_aceptar = tk.Button(
        ventana_solicitudes,
        text="Aceptar",
        font=("Arial", 12),
        command=lambda: aceptar_solicitud(lista_solicitudes, ventana_solicitudes)
    )
    btn_aceptar.pack(pady=10)

    # Mostrar los solicitantes y sus solicitudes en la lista circular
    actual = listaSolicitantes.primero
    contador = 0
    while contador < listaSolicitantes.tamanio:
        solicitante = actual.valor
        if solicitante.imagenes.tamanio > 0:  # Verificar si tiene imágenes solicitadas
            texto = f"ID: {solicitante.id}, Nombre: {solicitante.nombre}, Solicitudes: {solicitante.imagenes.tamanio}"
            lista_solicitudes.insert(tk.END, texto)
        actual = actual.siguiente
        contador += 1

    ventana_solicitudes.mainloop()

def aceptar_solicitud(lista_solicitudes, ventana_solicitudes):
    global solicitante_seleccionado
    seleccion = lista_solicitudes.curselection()
    
    if not seleccion:
        messagebox.showwarning("Advertencia", "Debe seleccionar una solicitud.")
        return
    
    indice = seleccion[0]
    texto = lista_solicitudes.get(indice)
    solicitante_id = texto.split(",")[0].split(":")[1].strip()
    
    solicitante_seleccionado = listaSolicitantes.buscar(solicitante_id)
    if not solicitante_seleccionado:
        messagebox.showerror("Error", "No se encontró el solicitante.")
        return
    
    for nodo in solicitante_seleccionado.imagenes:
        # Cambia de nodo.valor.ruta_imagen a nodo.valor.ruta_xml
        procesar_xml_y_graficar(nodo.valor.ruta_xml, solicitante_id)
    
    messagebox.showinfo("Éxito", f"Imágenes del solicitante {solicitante_id} procesadas.")
    ventana_solicitudes.destroy()

def procesar_xml_y_graficar(xml_path, solicitante_id):
    try:
        # Parsear el archivo XML
        tree = ET.parse(xml_path)
        root = tree.getroot()
        
        # Obtener el nombre y ID del dibujo
        nombre_dibujo = root.find("nombre").text
        id_dibujo = root.find("nombre").attrib.get("id")
        
        # Crear la matriz dispersa
        matriz = MatrizDispersa()
        
        # Procesar cada pixel
        for pixel in root.find("diseño").findall("pixel"):
            fila = int(pixel.attrib["fila"])
            col = int(pixel.attrib["col"])
            color = pixel.text.strip()
            matriz.insertar(fila, col, color)
        
        # Graficar y guardar el resultado
        ruta_dot = f"Reportes/{solicitante_id}_dibujo_{id_dibujo}.dot"
        ruta_png = f"Reportes/{solicitante_id}_dibujo_{id_dibujo}.png"
        matriz.graficar(id_dibujo)
        print(f"Gráfico generado: {ruta_png}")
    
    except ET.ParseError:
        print(f"Error al procesar el archivo XML: {xml_path}. Formato inválido.")
    except Exception as e:
        print(f"Error inesperado al procesar {xml_path}: {e}")

def mostrar_artista_menu(volver_al_login):
    # Crear la ventana principal
    ventana_artista = tk.Tk()
    ventana_artista.title("IPCArt-Studio - Módulo Artista")
    ventana_artista.geometry("600x400")
    ventana_artista.resizable(False, False)

    # Centrar la ventana en la pantalla
    screen_width = ventana_artista.winfo_screenwidth()
    screen_height = ventana_artista.winfo_screenheight()
    x_coordinate = int((screen_width / 2) - (600 / 2))
    y_coordinate = int((screen_height / 2) - (400 / 2))
    ventana_artista.geometry(f"600x400+{x_coordinate}+{y_coordinate}")

    # Función para cerrar sesión
    def cerrar_sesion():
        ventana_artista.destroy()
        volver_al_login()

    # Etiqueta de título
    titulo = tk.Label(ventana_artista, text="IPCArt-Studio", font=("Arial", 16, "bold"), pady=10)
    titulo.pack()

    # Botón "Aceptar"
    btn_aceptar = tk.Button(ventana_artista, text="Aceptar", font=("Arial", 12), width=12, height=1)
    btn_aceptar.place(x=80, y=100)

    # Información del solicitante
    info_frame = tk.Frame(ventana_artista, relief=tk.SUNKEN, borderwidth=2, width=300, height=80)
    info_frame.place(x=250, y=100)
    lbl_info1 = tk.Label(info_frame, text=f"Solicitante: ?", font=("Arial", 10))
    lbl_info1.pack(anchor="w", padx=10, pady=5)
    lbl_info2 = tk.Label(info_frame, text=f"Imagen: ?", font=("Arial", 10))
    lbl_info2.pack(anchor="w", padx=10, pady=5)

    # Botones "Ver Cola" y "Imágenes Solicitadas"
    btn_ver_cola = tk.Button(ventana_artista, text="Ver Cola", font=("Arial", 12), width=15)
    btn_ver_cola.place(x=80, y=200)

    btn_imagenes_solicitadas = tk.Button(ventana_artista, text="Imágenes Solicitadas", font=("Arial", 12), width=15, command=ver_imagenes_solicitadas)
    btn_imagenes_solicitadas.place(x=80, y=250)

    # Marco de Reportes
    reporte_frame = tk.Frame(ventana_artista, relief=tk.SUNKEN, borderwidth=2, width=200, height=120)
    reporte_frame.place(x=350, y=200)
    lbl_reporte = tk.Label(reporte_frame, text="Reportes", font=("Arial", 12, "bold"))
    lbl_reporte.pack(pady=10)

    # Botón "Cerrar Sesión"
    btn_cerrar = tk.Button(ventana_artista, text="Cerrar Sesión", font=("Arial", 10), command=cerrar_sesion)
    btn_cerrar.place(x=500, y=20)

    # Ejecutar la ventana
    ventana_artista.mainloop()

