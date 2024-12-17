import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

def mostrar_solicitante_menu(volver_al_login):
    # Crear la ventana principal
    ventana_solicitante = tk.Tk()
    ventana_solicitante.title("IPCArt-Studio - Módulo Solicitante")
    ventana_solicitante.geometry("600x400")
    ventana_solicitante.resizable(False, False)

    # Centrar la ventana en la pantalla
    screen_width = ventana_solicitante.winfo_screenwidth()
    screen_height = ventana_solicitante.winfo_screenheight()
    x_coordinate = int((screen_width / 2) - (600 / 2))
    y_coordinate = int((screen_height / 2) - (400 / 2))
    ventana_solicitante.geometry(f"600x400+{x_coordinate}+{y_coordinate}")

    # Función de cerrar sesión
    def cerrar_sesion():
        ventana_solicitante.destroy()
        volver_al_login()

    # Función de cargar una imagen
    def cargar_imagen():
        ruta_imagen = filedialog.askopenfilename(
            title="Seleccionar una imagen",
            filetypes=[("Archivos de imagen", "*.png *.jpg *.jpeg *.bmp")]
        )
        if ruta_imagen:
            try:
                img = Image.open(ruta_imagen)
                img.thumbnail((300, 200))  # Ajustar tamaño
                img_tk = ImageTk.PhotoImage(img)
                label_imagen.config(image=img_tk)
                label_imagen.image = img_tk
                messagebox.showinfo("Imagen Cargada", "La imagen se ha cargado correctamente.")
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo cargar la imagen: {e}")

    # Botones de la izquierda
    frame_botones = tk.Frame(ventana_solicitante)
    frame_botones.pack(side=tk.LEFT, padx=20, pady=20)

    btn_cargar_figura = tk.Button(frame_botones, text="Cargar Figura", font=("Arial", 12), command=cargar_imagen)
    btn_cargar_figura.pack(pady=10)

    btn_solicitar = tk.Button(frame_botones, text="Solicitar", font=("Arial", 12))
    btn_solicitar.pack(pady=10)

    btn_ver_pila = tk.Button(frame_botones, text="Ver Pila", font=("Arial", 12))
    btn_ver_pila.pack(pady=10)

    btn_ver_lista = tk.Button(frame_botones, text="Ver Lista", font=("Arial", 12))
    btn_ver_lista.pack(pady=10)

    # Marco para la imagen
    frame_imagen = tk.Frame(ventana_solicitante, relief=tk.SUNKEN, borderwidth=2, width=300, height=200)
    frame_imagen.place(x=220, y=100)
    frame_imagen.pack_propagate(False)

    label_imagen = tk.Label(frame_imagen, text="Sin imagen cargada")
    label_imagen.pack()

    # Botón de cerrar sesión
    btn_cerrar_sesion = tk.Button(ventana_solicitante, text="Cerrar Sesión", font=("Arial", 10), command=cerrar_sesion)
    btn_cerrar_sesion.place(x=500, y=20)

    # Etiqueta de título
    titulo = tk.Label(ventana_solicitante, text="Solicitar", font=("Arial", 18, "bold"))
    titulo.place(x=20, y=20)

    # Ejecutar la ventana
    ventana_solicitante.mainloop()
