import tkinter as tk
from tkinter import filedialog, messagebox
import xml.etree.ElementTree as ET
from clases.solicitud_pila import SolicitudPila
from listas.listas import listaSolicitantes, id_logueado

def mostrar_solicitante_menu(volver_al_login):
    global id_logueado
    ventana_solicitante = tk.Tk()
    ventana_solicitante.title("IPCArt-Studio - Módulo Solicitante")
    ventana_solicitante.geometry("700x400")
    ventana_solicitante.resizable(False, False)

    # Centrar la ventana en la pantalla
    screen_width = ventana_solicitante.winfo_screenwidth()
    screen_height = ventana_solicitante.winfo_screenheight()
    x_coordinate = int((screen_width / 2) - (700 / 2))
    y_coordinate = int((screen_height / 2) - (400 / 2))
    ventana_solicitante.geometry(f"700x400+{x_coordinate}+{y_coordinate}")

    # Función para cerrar sesión
    def cerrar_sesion():
        ventana_solicitante.destroy()
        volver_al_login()

    # Función para cargar XML
    def cargar_xml_figuras():
        global id_logueado
        ruta_xml = filedialog.askopenfilename(
            title="Seleccionar un archivo XML",
            filetypes=[("Archivos XML", "*.xml")]
        )
        if ruta_xml:
            try:
                tree = ET.parse(ruta_xml)
                root = tree.getroot()
                figura_id = ""
                if root.tag == "figura":
                    for elemento in root:
                        if elemento.tag == "nombre":
                            figura_id = elemento.attrib.get("id", "")

                if not figura_id:
                    messagebox.showerror("Error", "El archivo XML no contiene un ID válido.")
                    return

                nueva_solicitud = SolicitudPila(figura_id, ruta_xml)
                listaSolicitantes.insertaraPilaUsuario(id_logueado, nueva_solicitud)
                messagebox.showinfo("Figura Cargada", f"Figura '{figura_id}' añadida correctamente.")
            except ET.ParseError:
                messagebox.showerror("Error", "El archivo XML tiene un formato incorrecto.")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo procesar el archivo: {e}")

    # Configuración de la interfaz gráfica
    titulo = tk.Label(ventana_solicitante, text="Solicitar", font=("Arial", 20, "bold"))
    titulo.place(x=50, y=20)

    # Botones en el lado izquierdo
    btn_cargar_figura = tk.Button(ventana_solicitante, text="Cargar Figura", font=("Arial", 12), command=cargar_xml_figuras)
    btn_cargar_figura.place(x=50, y=80, width=150, height=40)

    btn_solicitar = tk.Button(ventana_solicitante, text="Solicitar", font=("Arial", 12))
    btn_solicitar.place(x=50, y=130, width=150, height=40)

    btn_ver_pila = tk.Button(ventana_solicitante, text="Ver Pila", font=("Arial", 12))
    btn_ver_pila.place(x=50, y=180, width=150, height=40)

    btn_ver_lista = tk.Button(ventana_solicitante, text="Ver Lista", font=("Arial", 12))
    btn_ver_lista.place(x=50, y=230, width=150, height=40)

    # Marco para la visualización de imágenes
    marco_imagen = tk.Frame(ventana_solicitante, relief=tk.SUNKEN, borderwidth=2, bg="lightgray")
    marco_imagen.place(x=250, y=80, width=400, height=250)

    etiqueta_imagen = tk.Label(marco_imagen, text="Aquí se mostrará la imagen", bg="lightgray", font=("Arial", 12))
    etiqueta_imagen.place(relx=0.5, rely=0.5, anchor="center")

    # Botón "Cerrar Sesión" en la parte superior derecha
    btn_cerrar_sesion = tk.Button(ventana_solicitante, text="Cerrar Sesión", font=("Arial", 10), command=cerrar_sesion)
    btn_cerrar_sesion.place(x=600, y=20, width=90, height=30)

    ventana_solicitante.mainloop()
