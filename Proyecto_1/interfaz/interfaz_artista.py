import tkinter as tk
from tkinter import messagebox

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
    lbl_info1 = tk.Label(info_frame, text="Solicitante: IPC-001", font=("Arial", 10))
    lbl_info1.pack(anchor="w", padx=10, pady=5)
    lbl_info2 = tk.Label(info_frame, text="Imagen: Kirby", font=("Arial", 10))
    lbl_info2.pack(anchor="w", padx=10, pady=5)

    # Botones "Ver Cola" y "Imágenes Solicitadas"
    btn_ver_cola = tk.Button(ventana_artista, text="Ver Cola", font=("Arial", 12), width=15)
    btn_ver_cola.place(x=80, y=200)

    btn_imagenes_solicitadas = tk.Button(ventana_artista, text="Imágenes Solicitadas", font=("Arial", 12), width=15)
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
