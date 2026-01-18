# -*- coding: utf-8 -*-

import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

# -----------------------------
# Base de datos
# -----------------------------
conn = sqlite3.connect("casos.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS casos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tipo TEXT,
    responsable TEXT,
    descripcion TEXT,
    estado TEXT
)
""")
conn.commit()

# -----------------------------
# Ventana principal
# -----------------------------
root = tk.Tk()
root.title("Sistema de Control de Casos Administrativos")
root.geometry("750x450")

# -----------------------------
# Funciones
# -----------------------------
def registrar_caso():
    if tipo_var.get() == "" or responsable_var.get() == "":
        messagebox.showwarning("Error", "Tipo y Responsable son obligatorios")
        return

    cursor.execute(
        "INSERT INTO casos (tipo, responsable, descripcion, estado) VALUES (?, ?, ?, ?)",
        (
            tipo_var.get(),
            responsable_var.get(),
            descripcion_text.get("1.0", tk.END),
            "Abierto"
        )
    )
    conn.commit()
    messagebox.showinfo("Correcto", "Caso registrado correctamente")
    limpiar_campos()
    cargar_casos()

def cargar_casos():
    for fila in tabla.get_children():
        tabla.delete(fila)

    cursor.execute("SELECT * FROM casos")
    for caso in cursor.fetchall():
        tabla.insert("", tk.END, values=caso)

def actualizar_estado():
    seleccionado = tabla.focus()
    if not seleccionado:
        messagebox.showwarning("Error", "Selecciona un caso de la tabla")
        return

    caso_id = tabla.item(seleccionado)["values"][0]
    nuevo_estado = estado_combo.get()

    if nuevo_estado == "":
        messagebox.showwarning("Error", "Selecciona un estado")
        return

    cursor.execute(
        "UPDATE casos SET estado=? WHERE id=?",
        (nuevo_estado, caso_id)
    )
    conn.commit()
    cargar_casos()

def limpiar_campos():
    tipo_var.set("")
    responsable_var.set("")
    descripcion_text.delete("1.0", tk.END)

# -----------------------------
# Formulario
# -----------------------------
tipo_var = tk.StringVar()
responsable_var = tk.StringVar()

tk.Label(root, text="Tipo de caso").place(x=20, y=20)
tk.Entry(root, textvariable=tipo_var, width=30).place(x=150, y=20)

tk.Label(root, text="Responsable").place(x=20, y=60)
tk.Entry(root, textvariable=responsable_var, width=30).place(x=150, y=60)

tk.Label(root, text="Descripción").place(x=20, y=100)
descripcion_text = tk.Text(root, width=40, height=4)
descripcion_text.place(x=150, y=100)

tk.Button(root, text="Registrar caso", command=registrar_caso, width=20)\
    .place(x=150, y=180)

# -----------------------------
# Tabla de casos
# -----------------------------
columnas = ("ID", "Tipo", "Responsable", "Descripción", "Estado")
tabla = ttk.Treeview(root, columns=columnas, show="headings", height=8)

for col in columnas:
    tabla.heading(col, text=col)
    tabla.column(col, width=130)

tabla.place(x=20, y=230)

# -----------------------------
# Actualizar estado
# -----------------------------
tk.Label(root, text="Cambiar estado a:").place(x=450, y=250)

estado_combo = ttk.Combobox(
    root,
    values=["Abierto", "En proceso", "Cerrado"],
    state="readonly"
)
estado_combo.place(x=450, y=280)

tk.Button(
    root,
    text="Actualizar estado",
    command=actualizar_estado,
    width=20
).place(x=450, y=320)

# -----------------------------
# Cargar datos y ejecutar
# -----------------------------
cargar_casos()
root.mainloop()
