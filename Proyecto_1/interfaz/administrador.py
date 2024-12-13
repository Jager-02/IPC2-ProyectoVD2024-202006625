import tkinter as tk
import xml.etree.ElementTree as ET
from tkinter import filedialog, messagebox
from listas.lista_doble.lista_doble import ListaDoble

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

    btn_view_solicitants = tk.Button(frame_left, text="Ver Solicitantes", font=("Arial", 12), command=view_solicitants)
    btn_view_solicitants.pack(pady=10)

    btn_view_artists = tk.Button(frame_left, text="Ver Artistas", font=("Arial", 12), command=view_artists)
    btn_view_artists.pack(pady=10)

    # Marco para el reporte
    frame_report = tk.Frame(admin_menu, relief=tk.SUNKEN, borderwidth=2, width=250, height=200)
    frame_report.pack(side=tk.RIGHT, padx=20, pady=20)
    frame_report.pack_propagate(False)

    report_label = tk.Label(frame_report, text="Reporte", font=("Arial", 14))
    report_label.pack(pady=10)

    # Botón de cerrar sesión
    btn_logout = tk.Button(admin_menu, text="Cerrar Sesión", font=("Arial", 12), fg="red", command=cerrar_sesion)
    btn_logout.place(x=400, y=20)

    # Ejecutar la ventana del administrador
    admin_menu.mainloop()

def cargar_solicitantes():
    # Seleccionar archivo XML
    ruta_archivo = filedialog.askopenfilename(
        title="Seleccionar archivo XML para solicitantes",
        filetypes=[("Archivos XML", "*.xml")]
    )
    if not ruta_archivo:
        messagebox.showwarning("Carga de Solicitantes", "No se seleccionó ningún archivo.")
        return

    try:
        solicitantes = ListaDoble()  # Inicializar lista doblemente enlazada
        tree = ET.parse(ruta_archivo)
        root = tree.getroot()

        for solicitante in root.findall('solicitante'):
            id_solicitante = solicitante.get('id')
            pwd = solicitante.get('pwd')
            nombre = solicitante.find('NombreCompleto').text
            correo = solicitante.find('CorreoElectronico').text
            telefono = solicitante.find('NumeroTelefono').text
            direccion = solicitante.find('Direccion').text

            # Validaciones básicas
            if not id_solicitante.startswith("IPC-"):
                print(f"ID inválido: {id_solicitante}")
                continue

            # Agregar solicitante a la lista
            solicitantes.agregar_final({
                "Id": id_solicitante,
                "Pwd": pwd,
                "Nombre": nombre,
                "Correo": correo,
                "Telefono": telefono,
                "Direccion": direccion
            })

        messagebox.showinfo("Carga de Solicitantes", "Los solicitantes fueron cargados exitosamente.")
        # Aquí podrías llamar a otra función para visualizar la lista
    except ET.ParseError as e:
        messagebox.showerror("Error", f"Error al parsear el archivo XML: {e}")
    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error: {e}")


def cargar_artistas():
    file_paths = filedialog.askopenfilenames(
        title="Select XML Files for Artists",
        filetypes=[("XML Files", "*.xml")]
    )
    if file_paths:
        messagebox.showinfo("Load Artists", f"Loaded {len(file_paths)} artist files successfully!")
    else:
        messagebox.showwarning("Load Artists", "No files selected!")

def view_solicitants():
    messagebox.showinfo("View Solicitants", "Displaying solicitants report...")
    # Aquí iría la lógica para mostrar el reporte de solicitantes

def view_artists():
    messagebox.showinfo("View Artists", "Displaying artists report...")
    # Aquí iría la lógica para mostrar el reporte de artistas
