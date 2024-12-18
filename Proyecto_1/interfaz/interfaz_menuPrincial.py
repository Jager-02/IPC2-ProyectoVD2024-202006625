import tkinter as tk
from tkinter import filedialog, messagebox
from interfaz.interfaz_administrador import mostrar_admin_menu
from interfaz.interfaz_artista import mostrar_artista_menu
from interfaz.interfaz_solicitante import mostrar_solicitante_menu
from listas.listas import listaSolicitantes, listaArtistas, colaSolicitantes, id_logueado, set_id_logueado
from listas.matrizDispersa.matrizDispersa import MatrizDispersa

# Función de inicio de sesión
def login():
    global id_logueado
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    # Verificar si el usuario es un administrador
    if username == "1" and password == "2":
        messagebox.showinfo("Login exitoso", "Bienvenido administrador")
        app.destroy()
        mostrar_admin_menu(mostrar_login)
        return
    
    # Verificar si el usuario es un artista
    elif username.startswith("ART-") and listaArtistas.loginUsuario(username, password):
        set_id_logueado(username)
        print(f"ID logueado asignado: {id_logueado}")
        messagebox.showinfo("Login exitoso", "Bienvenido artista")
        app.destroy()
        mostrar_artista_menu(mostrar_login)
        return
    
    # Verificar si el usuario es un solicitante
    elif username.startswith("IPC-") and listaSolicitantes.login(username, password):
        set_id_logueado(username)
        print(f"ID logueado asignado: {id_logueado}") # Debug
        messagebox.showinfo("Login exitoso", "Bienvenido solicitante")
        app.destroy()
        mostrar_solicitante_menu(mostrar_login)
        return
    
# Función para mostrar la ventana de inicio de sesión
def mostrar_login():
    global app, username_entry, password_entry

    # Crear la ventana principal
    app = tk.Tk()
    app.title("IPCArt-Studio Login")
    app.geometry("400x300")

    # Centrar la ventana
    screen_width = app.winfo_screenwidth()
    screen_height = app.winfo_screenheight()
    x_coordinate = int((screen_width / 2) - (400 / 2))
    y_coordinate = int((screen_height / 2) - (300 / 2))
    app.geometry(f"400x300+{x_coordinate}+{y_coordinate}")

    # Etiquetas y entradas
    tk.Label(app, text="Username:", font=("Arial", 12)).pack(pady=10)
    username_entry = tk.Entry(app, font=("Arial", 12))
    username_entry.pack()

    tk.Label(app, text="Password:", font=("Arial", 12)).pack(pady=10)
    password_entry = tk.Entry(app, show="*", font=("Arial", 12))
    password_entry.pack()

    # Botón de login
    login_button = tk.Button(app, text="Login", font=("Arial", 12), command=login)
    login_button.pack(pady=20)

    app.mainloop()

# Ejecutar la ventana de inicio de sesión
if __name__ == "__main__":
    mostrar_login()
