import tkinter as tk
from tkinter import messagebox

def accept_request():
    messagebox.showinfo("Accept Request", "Request accepted successfully!")
    # Aquí se implementaría la lógica para aceptar la solicitud

def view_queue():
    messagebox.showinfo("View Queue", "Displaying the request queue...")
    # Aquí se implementaría la lógica para mostrar la cola de solicitudes

def view_processed_images():
    messagebox.showinfo("Processed Images", "Displaying processed images...")
    # Aquí se implementaría la lógica para mostrar las imágenes procesadas

def logout():
    user_interface.destroy()
    messagebox.showinfo("Logout", "Logged out successfully!")

# Crear ventana principal
user_interface = tk.Tk()
user_interface.title("IPCArt-Studio - User Interface")
user_interface.geometry("600x400")
user_interface.resizable(False, False)

# Centrar la ventana en la pantalla
screen_width = user_interface.winfo_screenwidth()
screen_height = user_interface.winfo_screenheight()
window_width = 600
window_height = 400
x_coordinate = int((screen_width / 2) - (window_width / 2))
y_coordinate = int((screen_height / 2) - (window_height / 2))
user_interface.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

# Etiqueta de título
header = tk.Label(user_interface, text="IPCArt-Studio", font=("Arial", 16, "bold"), pady=10)
header.pack()

# Botón para aceptar solicitudes
btn_accept = tk.Button(user_interface, text="Aceptar", font=("Arial", 12), command=accept_request)
btn_accept.place(x=50, y=80, width=120, height=40)

# Marco para mostrar información de la solicitud
frame_request_info = tk.Frame(user_interface, relief=tk.SUNKEN, borderwidth=2, width=300, height=100)
frame_request_info.place(x=200, y=70)
frame_request_info.pack_propagate(False)

label_request_info = tk.Label(frame_request_info, text="Solicitante: IPC-001\nImagen: Kirby", font=("Arial", 12), justify=tk.LEFT)
label_request_info.pack(pady=10, padx=10)

# Botones de la parte izquierda
btn_view_queue = tk.Button(user_interface, text="Ver Cola", font=("Arial", 12), command=view_queue)
btn_view_queue.place(x=50, y=150, width=120, height=40)

btn_view_processed = tk.Button(user_interface, text="Imágenes Solicitadas", font=("Arial", 12), command=view_processed_images)
btn_view_processed.place(x=50, y=220, width=120, height=60)

# Marco para mostrar reportes
frame_reports = tk.Frame(user_interface, relief=tk.SUNKEN, borderwidth=2, width=300, height=150)
frame_reports.place(x=200, y=200)
frame_reports.pack_propagate(False)

label_reports = tk.Label(frame_reports, text="Reportes", font=("Arial", 14))
label_reports.pack(pady=10)

# Botón para cerrar sesión
btn_logout = tk.Button(user_interface, text="Cerrar Sesión", font=("Arial", 12), fg="red", command=logout)
btn_logout.place(x=500, y=20)

# Ejecutar la ventana
user_interface.mainloop()
