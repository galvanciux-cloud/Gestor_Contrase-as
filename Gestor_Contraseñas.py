#-------------------------------------------------------------------------------
# Name:        Gestor de Contraseñas
# Author:      Pablo Galván
# Created:     10/08/2025
# --------------------------------------------------------------------------------

import base64
import json
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
import os
import tkinter as tk
from tkinter import ttk, messagebox




# --- Configuración de seguridad ---
salt = b'f\x14\x8e\x95\x9f\x91\xd6\xe2\xcb\xad\x8a\x07\x01\x16\x19\x04'
master_key = None
passwords = {}

def generate_key(master_password):
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
    )
    key = base64.urlsafe_b64encode(kdf.derive(master_password.encode()))
    return key

def load_passwords(key):
    if os.path.exists('passwords.enc'):
        with open('passwords.enc', 'rb') as f:
            fernet = Fernet(key)
            encrypted_data = f.read()
            try:
                decrypted_data = fernet.decrypt(encrypted_data)
                return json.loads(decrypted_data.decode())
            except Exception as e:
                return None
    return {}

def save_passwords():
    if master_key:
        with open('passwords.enc', 'wb') as f:
            fernet = Fernet(master_key)
            encrypted_data = fernet.encrypt(json.dumps(passwords).encode())
            f.write(encrypted_data)
        messagebox.showinfo("Éxito", "Cambios guardados exitosamente.")

# --- Funciones de la interfaz gráfica ---

def login(login_window, master_password_entry):
    global master_key, passwords
    master_password = master_password_entry.get()
    master_key = generate_key(master_password)
    
    passwords = load_passwords(master_key)
    
    if passwords is None:
        messagebox.showerror("Error", "Clave maestra incorrecta.")
    else:
        login_window.destroy()
        create_main_window()

def add_password(service_entry, password_entry, passwords_listbox):
    service = service_entry.get()
    password = password_entry.get()
    if service and password:
        passwords[service] = password
        save_passwords()
        clear_entries(service_entry, password_entry)
        update_passwords_list(passwords_listbox)
    else:
        messagebox.showwarning("Advertencia", "Por favor, completa ambos campos.")

def delete_password(passwords_listbox):
    try:
        selected_service = passwords_listbox.get(passwords_listbox.curselection())
        del passwords[selected_service]
        save_passwords()
        update_passwords_list(passwords_listbox)
    except tk.TclError:
        messagebox.showwarning("Advertencia", "Selecciona un servicio para eliminar.")

def show_password(passwords_listbox):
    try:
        selected_service = passwords_listbox.get(passwords_listbox.curselection())
        password = passwords[selected_service]
        messagebox.showinfo(f"Contraseña de {selected_service}", f"La contraseña es: {password}")
    except tk.TclError:
        messagebox.showwarning("Advertencia", "Selecciona un servicio para ver la contraseña.")

def update_passwords_list(passwords_listbox):
    passwords_listbox.delete(0, tk.END)
    for service in passwords.keys():
        passwords_listbox.insert(tk.END, service)

def clear_entries(service_entry, password_entry):
    service_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)

def create_login_window():
    login_window = tk.Tk()
    login_window.title("Inicio de Sesión")
    login_window.geometry("300x150")
    login_window.resizable(False, False)

    login_frame = ttk.Frame(login_window, padding="10")
    login_frame.pack(expand=True)

    ttk.Label(login_frame, text="Ingresa tu clave maestra:").pack(pady=(0, 10))
    master_password_entry = ttk.Entry(login_frame, show="*")
    master_password_entry.pack()

    login_button = ttk.Button(login_frame, text="Entrar", command=lambda: login(login_window, master_password_entry))
    login_button.pack(pady=(10, 0))

    login_window.mainloop()

def create_main_window():
    main_window = tk.Tk()
    main_window.title("Gestor de Contraseñas")
    main_window.geometry("450x500")
    main_window.resizable(False, False)

    main_frame = ttk.Frame(main_window, padding="10")
    main_frame.pack(expand=True, fill="both")

    add_frame = ttk.LabelFrame(main_frame, text="Añadir/Guardar Contraseña", padding="10")
    add_frame.pack(fill="x", pady="10")

    ttk.Label(add_frame, text="Servicio:").pack(anchor="w", pady=(0, 2))
    service_entry = ttk.Entry(add_frame)
    service_entry.pack(fill="x")

    ttk.Label(add_frame, text="Contraseña:").pack(anchor="w", pady=(5, 2))
    password_entry = ttk.Entry(add_frame, show="*")
    password_entry.pack(fill="x")

    add_button = ttk.Button(add_frame, text="Guardar", command=lambda: add_password(service_entry, password_entry, passwords_listbox))
    add_button.pack(fill="x", pady=(10, 0))

    manage_frame = ttk.LabelFrame(main_frame, text="Contraseñas Guardadas", padding="10")
    manage_frame.pack(fill="both", expand=True)

    scrollbar = ttk.Scrollbar(manage_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    passwords_listbox = tk.Listbox(manage_frame, yscrollcommand=scrollbar.set)
    passwords_listbox.pack(side=tk.LEFT, fill="both", expand=True)
    scrollbar.config(command=passwords_listbox.yview)

    action_frame = ttk.Frame(manage_frame)
    action_frame.pack(fill="x", pady=(10, 0))

    show_button = ttk.Button(action_frame, text="Ver Contraseña", command=lambda: show_password(passwords_listbox))
    show_button.pack(side=tk.LEFT, expand=True, fill="x", padx=(0, 5))

    delete_button = ttk.Button(action_frame, text="Eliminar", command=lambda: delete_password(passwords_listbox))
    delete_button.pack(side=tk.LEFT, expand=True, fill="x", padx=(5, 0))

    update_passwords_list(passwords_listbox)
    main_window.mainloop()

if __name__ == "__main__":
    create_login_window()