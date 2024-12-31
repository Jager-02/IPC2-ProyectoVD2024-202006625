import tkinter as tk
import xml.etree.ElementTree as ET
from tkinter import filedialog, messagebox
from clases.solicitante import Solicitante
from clases.artista import Artista
from listas.listas import (colaSolicitantes, id_logueado, listaArtistas, listaSolicitantes)
from PIL import Image, ImageTk

def mostrar_admin_menu(volver_al_login):
    # Crear una nueva ventana principal
    admin_menu = tk.Tk()
    admin_menu.title("IPCArt-Studio - Admin Menu")
    admin_menu.geometry("500x400")
    admin_menu.resizable(False, False)

    # Centrar la ventana en la pantalla
    screen_width = admin_menu.winfo_screenwidth()
    screen_height = admin_menu.winfo_screenheight()
    window_width = 500
    window_height = 400
    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = int((screen_height / 2) - (window_height / 2))
    admin_menu.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    # Función de cerrar sesión
    def cerrar_sesion():
        admin_menu.destroy()
        volver_al_login()

    # Etiqueta de título
    header = tk.Label(admin_menu, text="IPCArt-Studio", font=("Arial", 16, "bold"), pady=10)
    header.pack()

    # Marco para botones de carga
    frame_top = tk.Frame(admin_menu)
    frame_top.pack(pady=10)

    btn_load_solicitants = tk.Button(frame_top, text="Cargar Solicitantes", font=("Arial", 12), command=cargar_solicitantes)
    btn_load_solicitants.grid(row=0, column=0, padx=10)

    btn_load_artists = tk.Button(frame_top, text="Cargar Artistas", font=("Arial", 12), command=cargar_artistas)
    btn_load_artists.grid(row=0, column=1, padx=10)

    # Marco para botones de visualización
    frame_left = tk.Frame(admin_menu)
    frame_left.pack(side=tk.LEFT, padx=20, pady=20)

    btn_view_solicitants = tk.Button(frame_left, text="Ver Solicitantes", font=("Arial", 12), command=ver_solicitantes)
    btn_view_solicitants.pack(pady=10)

    btn_view_artists = tk.Button(frame_left, text="Ver Artistas", font=("Arial", 12), command=ver_artistas)
    btn_view_artists.pack(pady=10)

    # Marco para el reporte
    frame_report = tk.Frame(admin_menu, relief=tk.SUNKEN, borderwidth=2, width=250, height=200)
    frame_report.pack(side=tk.RIGHT, padx=20, pady=20)
    frame_report.pack_propagate(False)

    report_label = tk.Label(frame_report, text="Reporte", font=("Arial", 14))
    report_label.pack(pady=10)

    # Botón para generar reportes
    btn_generate_report = tk.Button(frame_left, text="Generar Reportes", font=("Arial", 12), command=generar_reportes)
    btn_generate_report.pack(pady=10)

    # Botón de cerrar sesión
    btn_logout = tk.Button(admin_menu, text="Cerrar Sesión", font=("Arial", 12), fg="red", command=cerrar_sesion)
    btn_logout.place(x=400, y=20)

    # Ejecutar la ventana del administrador
    admin_menu.mainloop()

def cargar_solicitantes():
    try:
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo XML para solicitantes",
            filetypes=[("Archivos XML", "*.xml")]
        )
        if not ruta:
            messagebox.showwarning("Carga de Solicitantes", "No se seleccionó ningún archivo.")
            return

        # Parsear el archivo XML
        tree = ET.parse(ruta)
        root = tree.getroot()

        if root.tag == "solicitantes":
            for solicitante in root:
                id = solicitante.attrib["id"]
                pwd = solicitante.attrib["pwd"]
                nombre, correo, telefono, direccion = '', '', '', ''
                for dato in solicitante:
                    if dato.tag == "NombreCompleto":
                        nombre = dato.text
                    elif dato.tag == "CorreoElectronico":
                        correo = dato.text
                    elif dato.tag == "NumeroTelefono":
                        telefono = dato.text
                    elif dato.tag == "Direccion":
                        direccion = dato.text
                nuevo_solicitante = Solicitante(id, pwd, nombre, correo, telefono, direccion)
                listaSolicitantes.insertar(nuevo_solicitante)

            messagebox.showinfo("Carga de Solicitantes", "Solicitantes cargados exitosamente.")
        else:
            messagebox.showerror("Error", "El archivo XML seleccionado no contiene solicitantes válidos.")
    except ET.ParseError:
        messagebox.showerror("Error", "Error al parsear el archivo XML.")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")

def cargar_artistas():
    
    try:
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo XML para artistas",
            filetypes=[("Archivos XML", "*.xml")]
        )
        if not ruta:
            messagebox.showwarning("Carga de Artistas", "No se seleccionó ningún archivo.")
            return

        # Parsear el archivo XML
        tree = ET.parse(ruta)
        root = tree.getroot()

        if root.tag == "Artistas":
            for artista in root:
                id = artista.attrib["id"]
                pwd = artista.attrib["pwd"]
                nombre, correo, telefono, especialidades, notas = '', '', '', '', ''
                for dato in artista:
                    if dato.tag == "NombreCompleto":
                        nombre = dato.text
                    elif dato.tag == "CorreoElectronico":
                        correo = dato.text
                    elif dato.tag == "NumeroTelefono":
                        telefono = dato.text
                    elif dato.tag == "Especialidades":
                        especialidades = dato.text
                    elif dato.tag == "NotasAdicionales":
                        notas = dato.text
                nuevo_artista = Artista(id, pwd, nombre, correo, telefono, especialidades, notas)
                listaArtistas.insertar(nuevo_artista)

            messagebox.showinfo("Carga de Artistas", "Artistas cargados exitosamente.")
        else:
            messagebox.showerror("Error", "El archivo XML seleccionado no contiene artistas válidos.")

    except ET.ParseError:
        messagebox.showerror("Error", "Error al parsear el archivo XML.")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")
        
def ver_artistas():
    # Crear una nueva ventana para mostrar artistas
    ventana_artistas = tk.Toplevel()
    ventana_artistas.title("Lista de Artistas")
    ventana_artistas.geometry("600x400")
    
    # Centrar la ventana en la pantalla
    screen_width = ventana_artistas.winfo_screenwidth()
    screen_height = ventana_artistas.winfo_screenheight()
    window_width = 600
    window_height = 400
    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = int((screen_height / 2) - (window_height / 2))
    ventana_artistas.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")
    
    # Frame principal
    frame = tk.Frame(ventana_artistas, padx=10, pady=10)
    frame.pack(fill=tk.BOTH, expand=True)

    # Recuadro de texto para mostrar artistas
    text_area = tk.Text(frame, wrap=tk.WORD, font=("Arial", 12))
    text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    # Obtener y mostrar los artistas
    actual = listaArtistas.primero
    if actual is None:
        text_area.insert(tk.END, "No hay artistas cargados.")
    else:
        while actual is not None:
            artista = actual.valor  # Objeto Artista
            datos = (
                f"ID: {artista.id}\n"
                f"Nombre: {artista.nombre}\n"
                f"Correo: {artista.correo}\n"
                f"Teléfono: {artista.telefono}\n"
                f"Especialidades: {artista.especialidades}\n"
                f"Notas: {artista.notasAdicionales}\n"
                "--------------------------------------\n"
            )
            text_area.insert(tk.END, datos)
            actual = actual.siguiente

    # Botón para cerrar la ventana
    btn_cerrar = tk.Button(frame, text="Cerrar", command=ventana_artistas.destroy)
    btn_cerrar.pack(pady=10)
 
def ver_solicitantes():
    # Crear una nueva ventana para mostrar solicitantes
    ventana_solicitantes = tk.Toplevel()
    ventana_solicitantes.title("Lista de Solicitantes")
    ventana_solicitantes.geometry("600x400")
    
    # Centrar la ventana en la pantalla
    screen_width = ventana_solicitantes.winfo_screenwidth()
    screen_height = ventana_solicitantes.winfo_screenheight()
    window_width = 600
    window_height = 400
    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = int((screen_height / 2) - (window_height / 2))
    ventana_solicitantes.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")
    
    # Frame principal
    frame = tk.Frame(ventana_solicitantes, padx=10, pady=10)
    frame.pack(fill=tk.BOTH, expand=True)

    # Recuadro de texto para mostrar solicitantes
    text_area = tk.Text(frame, wrap=tk.WORD, font=("Arial", 12))
    text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    # Obtener y mostrar los solicitantes
    actual = listaSolicitantes.primero
    if actual is None:
        text_area.insert(tk.END, "No hay solicitantes cargados.")
    else:
        while actual is not None:
            solicitante = actual.valor  # Objeto Solicitante
            datos = (
                f"ID: {solicitante.id}\n"
                f"Nombre: {solicitante.nombre}\n"
                f"Correo: {solicitante.correo}\n"
                f"Teléfono: {solicitante.telefono}\n"
                f"Dirección: {solicitante.direccion}\n"
                #f"Procesadas: {solicitante.procesadas.imprimirListaHaciaAdelante()}\n"
                "--------------------------------------\n"
            )
            text_area.insert(tk.END, datos)
            actual = actual.siguiente

    # Botón para cerrar la ventana
    btn_cerrar = tk.Button(frame, text="Cerrar", command=ventana_solicitantes.destroy)
    btn_cerrar.pack(pady=10)

def generar_reportes():
    try:
        import os
        carpeta_reportes = "Reportes"
        if not os.path.exists(carpeta_reportes):
            os.makedirs(carpeta_reportes)

        # Generar reportes
        listaSolicitantes.graficar(os.path.join(carpeta_reportes, "Solicitantes_listaDoble.png"))
        listaArtistas.graficar(os.path.join(carpeta_reportes, "Artistas_listaSimple.png"))

        messagebox.showinfo("Reportes Generados", "Los reportes han sido generados exitosamente en la carpeta 'Reportes'.")
    except Exception as e:
        messagebox.showerror("Error", f"Error al generar reportes: {e}")
