import tkinter as tk
from tkinter import messagebox
from interfaz.interfaz_administrador import mostrar_admin_menu
from interfaz.interfaz_artista import mostrar_artista_menu
from interfaz.interfaz_solicitante import mostrar_solicitante_menu
from listas.listas import listaArtistas, listaSolicitantes, id_logueado # Importar listas globales

# Función de inicio de sesión
def login():
    global id_logueado  # Declarar id_logueado como global
    username = username_entry.get().strip()
    password = password_entry.get().strip()

    # Validar si es un Artista (ART-)
    if username.startswith("ART-"):
        if listaArtistas.loginUsuario(username, password):  # Validación en lista simple
            id_logueado = username  # Guardar el ID del artista logueado
            messagebox.showinfo("Login Successful", "Bienvenido, Artista")
            app.destroy()
            print(f"Usuario logueado: {id_logueado}") # Prueba de id_logueado
            mostrar_artista_menu(mostrar_login)
            return

    # Validar si es un Solicitante (IPC-)
    elif username.startswith("IPC-"):
        if listaSolicitantes.login(username, password):  # Validación en lista doble
            id_logueado = username  # Guardar el ID del solicitante logueado
            messagebox.showinfo("Login Successful", "Bienvenido, Solicitante")
            app.destroy()
            print(f"Usuario logueado: {id_logueado}") # Prueba de id_logueado
            mostrar_solicitante_menu(mostrar_login)
            return

    # Validar administrador
    elif username == "1" and password == "2":
        messagebox.showinfo("Login Successful", "Bienvenido, Administrador")
        app.destroy()
        mostrar_admin_menu(mostrar_login)
        return
    
    # Si no coincide ningún usuario
    messagebox.showerror("Login Failed", "Usuario o contraseña incorrectos.")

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
