import tkinter as tk
from tkinter import messagebox

def show_gallery():
    def show_previous():
        messagebox.showinfo("Previous", "Displaying previous image...")
        # Aquí iría la lógica para mostrar la imagen anterior

    def show_next():
        messagebox.showinfo("Next", "Displaying next image...")
        # Aquí iría la lógica para mostrar la siguiente imagen

    gallery_interface = tk.Toplevel()
    gallery_interface.title("IPCArt-Studio - Gallery")
    gallery_interface.geometry("600x400")
    gallery_interface.resizable(False, False)

    # Centrar la ventana en la pantalla
    screen_width = gallery_interface.winfo_screenwidth()
    screen_height = gallery_interface.winfo_screenheight()
    window_width = 600
    window_height = 400
    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = int((screen_height / 2) - (window_height / 2))
    gallery_interface.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    # Etiqueta de título
    header = tk.Label(gallery_interface, text="IPCArt-Studio - Gallery", font=("Arial", 16, "bold"), pady=10)
    header.pack()

    # Botón para mostrar imagen anterior
    btn_previous = tk.Button(gallery_interface, text="Anterior", font=("Arial", 12), command=show_previous)
    btn_previous.place(x=50, y=180, width=100, height=40)

    # Marco para mostrar la imagen
    frame_image = tk.Frame(gallery_interface, relief=tk.SUNKEN, borderwidth=2, width=300, height=200)
    frame_image.place(x=150, y=100)
    frame_image.pack_propagate(False)

    label_image = tk.Label(frame_image, text="[Imagen Aquí]", font=("Arial", 12))
    label_image.pack(expand=True)

    # Botón para mostrar imagen siguiente
    btn_next = tk.Button(gallery_interface, text="Siguiente", font=("Arial", 12), command=show_next)
    btn_next.place(x=450, y=180, width=100, height=40)

    # Botón para cerrar la galería
    btn_close_gallery = tk.Button(gallery_interface, text="Cerrar", font=("Arial", 12), fg="red", command=gallery_interface.destroy)
    btn_close_gallery.place(x=500, y=20)

def load_figure():
    messagebox.showinfo("Cargar Figura", "Figura cargada exitosamente!")
    # Aquí iría la lógica para cargar una figura

def send_request():
    messagebox.showinfo("Solicitar", "Solicitud enviada exitosamente!")
    # Aquí iría la lógica para enviar una solicitud

def view_stack():
    messagebox.showinfo("Ver Pila", "Mostrando pila de figuras...")
    # Aquí iría la lógica para mostrar la pila de figuras

def view_list():
    messagebox.showinfo("Ver Lista", "Mostrando lista de imágenes...")
    # Aquí iría la lógica para mostrar la lista de imágenes

def logout():
    requester_interface.destroy()
    messagebox.showinfo("Logout", "Logged out successfully!")

# Crear ventana principal
requester_interface = tk.Tk()
requester_interface.title("IPCArt-Studio - Requester Interface")
requester_interface.geometry("600x400")
requester_interface.resizable(False, False)

# Centrar la ventana en la pantalla
screen_width = requester_interface.winfo_screenwidth()
screen_height = requester_interface.winfo_screenheight()
window_width = 600
window_height = 400
x_coordinate = int((screen_width / 2) - (window_width / 2))
y_coordinate = int((screen_height / 2) - (window_height / 2))
requester_interface.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

# Etiqueta de título
header = tk.Label(requester_interface, text="IPCArt-Studio", font=("Arial", 16, "bold"), pady=10)
header.pack()

# Subtítulo Solicitar
subtitle = tk.Label(requester_interface, text="Solicitar", font=("Arial", 14, "bold"), pady=10)
subtitle.place(x=50, y=50)

# Botones de la parte izquierda
btn_load_figure = tk.Button(requester_interface, text="Cargar Figura", font=("Arial", 12), command=load_figure)
btn_load_figure.place(x=50, y=100, width=120, height=40)

btn_send_request = tk.Button(requester_interface, text="Solicitar", font=("Arial", 12), command=send_request)
btn_send_request.place(x=50, y=160, width=120, height=40)

btn_view_stack = tk.Button(requester_interface, text="Ver Pila", font=("Arial", 12), command=view_stack)
btn_view_stack.place(x=50, y=220, width=120, height=40)

btn_view_list = tk.Button(requester_interface, text="Ver Lista", font=("Arial", 12), command=view_list)
btn_view_list.place(x=50, y=280, width=120, height=40)

# Marco para mostrar imagen o galería
frame_image = tk.Frame(requester_interface, relief=tk.SUNKEN, borderwidth=2, width=300, height=200)
frame_image.place(x=200, y=100)
frame_image.pack_propagate(False)

label_image = tk.Label(frame_image, text="[Imagen Aquí]", font=("Arial", 12))
label_image.pack(expand=True)

# Botón para abrir galería
btn_open_gallery = tk.Button(requester_interface, text="Abrir Galería", font=("Arial", 12), command=show_gallery)
btn_open_gallery.place(x=400, y=320, width=120, height=40)

# Botón para cerrar sesión
btn_logout = tk.Button(requester_interface, text="Cerrar Sesión", font=("Arial", 12), fg="red", command=logout)
btn_logout.place(x=500, y=20)

# Ejecutar la ventana
requester_interface.mainloop()
