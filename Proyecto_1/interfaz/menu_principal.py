import tkinter as tk
from tkinter import messagebox
from interfaz.administrador import *  # Importar el módulo del administrador

# Lista de usuarios predefinidos para pruebas
users = {
    "AdminIPC": {"password": "ARTIPC2", "type": "Admin"},
    "ART-101": {"password": "artistpass", "type": "Artist"},
    "IPC-202": {"password": "requesterpass", "type": "Requester"}
}

def login():
    username = username_entry.get().strip()
    password = password_entry.get().strip()
    
    if username in users:
        if users[username]["password"] == password:
            user_type = users[username]["type"]
            messagebox.showinfo("Login Successful", f"Welcome, {user_type}!")
            if user_type == "Admin":
                admin_module()
            elif user_type == "Artist":
                pass
                #artist_module()
            elif user_type == "Requester":
                pass
                #requester_module()
        else:
            messagebox.showerror("Login Failed", "Incorrect password!")
    else:
        messagebox.showerror("Login Failed", "User not found!")

def admin_module():
    # Cerrar la ventana de inicio de sesión
    app.destroy()
    # Llamar a la función para mostrar el menú del administrador
    mostrar_admin_menu(mostrar_login)

def mostrar_login():
    global app
    # Crear una nueva ventana para el inicio de sesión
    app = tk.Tk()
    app.title("IPCArt-Studio Login")
    app.geometry("400x300")

    # Centrar la ventana en la pantalla
    screen_width = app.winfo_screenwidth()
    screen_height = app.winfo_screenheight()
    window_width = 400
    window_height = 300
    x_coordinate = int((screen_width / 2) - (window_width / 2))
    y_coordinate = int((screen_height / 2) - (window_height / 2))
    app.geometry(f"{window_width}x{window_height}+{x_coordinate}+{y_coordinate}")

    # Etiquetas y entradas
    tk.Label(app, text="Username:", font=("Arial", 12)).pack(pady=10)
    global username_entry
    username_entry = tk.Entry(app, font=("Arial", 12))
    username_entry.pack()

    tk.Label(app, text="Password:", font=("Arial", 12)).pack(pady=10)
    global password_entry
    password_entry = tk.Entry(app, show="*", font=("Arial", 12))
    password_entry.pack()

    # Botón de login
    login_button = tk.Button(app, text="Login", font=("Arial", 12), command=login)
    login_button.pack(pady=20)

    # Ejecutar la nueva ventana
    app.mainloop()

# Mostrar la ventana de inicio de sesión inicial
mostrar_login()
