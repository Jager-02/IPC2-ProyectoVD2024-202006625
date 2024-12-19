import tkinter as tk
from tkinter import filedialog, messagebox
import xml.etree.ElementTree as ET
from clases.solicitud_pila import SolicitudPila
from listas.listas import listaSolicitantes, id_logueado, get_id_logueado
from listas.pila.pila import Pila

# Instancia global de la pila de solicitudes
pila = Pila()

# Función para cargar un archivo XML con figuras
def cargar_xml_figuras():
    id_logueado = get_id_logueado()
    print(f"ID logueado al cargar XML: {id_logueado}")  # Depuración

    if id_logueado is None:
        messagebox.showerror("Error", "No se ha iniciado sesión")
        return

    # Seleccionar archivo XML
    ruta_xml = filedialog.askopenfilename(
        title="Seleccionar archivo XML",
        filetypes=[("XML files", "*.xml")]
    )

    if not ruta_xml:
        messagebox.showwarning("Cargar Figura", "No se seleccionó ningún archivo")
        return

    try:
        # Parsear el XML
        tree = ET.parse(ruta_xml)
        root = tree.getroot()

        # Obtener el ID de la figura
        figura_id = ""
        if root.tag == "figura":
            for elemento in root:
                if elemento.tag == "nombre":
                    figura_id = elemento.attrib.get("id", "")
                    break

        if not figura_id:
            messagebox.showerror("Error", "No se encontró el ID de la figura")
            return

        # Crear una nueva solicitud y agregarla a la pila del solicitante
        nueva_solicitud = SolicitudPila(figura_id, ruta_xml)
        print(f"Figura ID: {figura_id}, Usuario logueado: {id_logueado}")  # Depuración
        listaSolicitantes.insertaraPilaUsuario(id_logueado, nueva_solicitud)
        messagebox.showinfo("Éxito", f"Figura ID: {figura_id} agregada a la pila")
    except ET.ParseError:
        messagebox.showerror("Error", "No se pudo parsear el archivo XML")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")

# Función para graficar la pila
def ver_pila():
    # Obtener el ID del usuario logueado
    id_logueado = get_id_logueado()
    print(f"ID logueado al graficar pila: {id_logueado}")  # Depuración

    if id_logueado is None:
        messagebox.showerror("Error", "No se ha iniciado sesión")
        return

    try:
        # Obtener la pila del usuario logueado
        pila_usuario = listaSolicitantes.obtenerPilaUsuario(id_logueado)
        if pila_usuario is None:
            messagebox.showwarning("Pila Vacía", "No hay elementos en la pila para graficar")
            return
        
        # Graficar la pila
        pila_usuario.graficar()
        messagebox.showinfo("Éxito", "La pila ha sido graficada correctamente.")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error al graficar la pila: {e}")

def solicitar():
    id_logueado = get_id_logueado()
    print(f"ID logueado al solicitar: {id_logueado}")  # Depuración

    if id_logueado is None:
        messagebox.showerror("Error", "No se ha iniciado sesión")
        return
    
    try:
        solicitante = listaSolicitantes.buscar(id_logueado)
        if solicitante is None:
            messagebox.showerror("Error", "No se encontró el solicitante")
            return
        
        while not solicitante.pila.isEmpty():
            solicitud = solicitante.popPila()
            solicitante.insertarImagen(solicitud)
            print(f"Solicitud {solicitud.id} transferida a la lista de imágenes del solicitante")

        messagebox.showinfo("Éxito", "Solicitudes transferidas a la lista de imágenes")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error al solicitar: {e}")

def ver_cola():
    """
    Funcion para graficar la lista circular doblemente enlazada de imagenes asociada al solicitante
    """
    id_logueado = get_id_logueado()
    print(f"ID logueado al graficar cola: {id_logueado}")  # Depuración

    if id_logueado is None:
        messagebox.showerror("Error", "No se ha iniciado sesión")
        return
    
    try:
        solicitante = listaSolicitantes.buscar(id_logueado)
        if solicitante is None or solicitante.imagenes is None:
            messagebox.showwarning("Cola Vacía", "No hay elementos en la lista de imágenes para graficar")
        
        solicitante.imagenes.graficar()
        messagebox.showinfo("Éxito", "Lista de imágenes graficada correctamente")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error al graficar la lista de imágenes: {e}")

# Menú del solicitante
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

    # Configuración de la interfaz gráfica
    titulo = tk.Label(ventana_solicitante, text="Solicitar", font=("Arial", 20, "bold"))
    titulo.place(x=50, y=20)

    # Botones en el lado izquierdo
    btn_cargar_figura = tk.Button(ventana_solicitante, text="Cargar Figura", font=("Arial", 12), command=cargar_xml_figuras)
    btn_cargar_figura.place(x=50, y=80, width=150, height=40)

    btn_solicitar = tk.Button(ventana_solicitante, text="Solicitar", font=("Arial", 12), command=solicitar)
    btn_solicitar.place(x=50, y=130, width=150, height=40)

    btn_ver_pila = tk.Button(ventana_solicitante, text="Ver Pila", font=("Arial", 12), command=ver_pila)
    btn_ver_pila.place(x=50, y=180, width=150, height=40)

    btn_ver_lista = tk.Button(ventana_solicitante, text="Ver Lista", font=("Arial", 12), command=ver_cola)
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
