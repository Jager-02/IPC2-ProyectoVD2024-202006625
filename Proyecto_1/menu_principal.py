import tkinter as tk
from tkinter import messagebox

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
            # Redirigir al módulo correspondiente
            if user_type == "Admin":
                admin_module()
            elif user_type == "Artist":
                artist_module()
            elif user_type == "Requester":
                requester_module()
        else:
            messagebox.showerror("Login Failed", "Incorrect password!")
    else:
        messagebox.showerror("Login Failed", "User not found!")

def admin_module():
    messagebox.showinfo("Admin Module", "You are now in the Admin Module!")
    # Aquí iría la implementación del módulo Administrador

def artist_module():
    messagebox.showinfo("Artist Module", "You are now in the Artist Module!")
    # Aquí iría la implementación del módulo Artistas

def requester_module():
    messagebox.showinfo("Requester Module", "You are now in the Requester Module!")
    # Aquí iría la implementación del módulo Solicitantes

# Interfaz de Tkinter
app = tk.Tk()
app.title("IPCArt-Studio Login")
app.geometry("400x300")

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

# Ejecución de la aplicación
app.mainloop()
