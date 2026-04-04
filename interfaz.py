import tkinter as tk
from tkinter import messagebox
import funciones as fn


def registrar_producto():
    nombre = entry_nombre.get()
    precio = entry_precio.get()
    stock = entry_stock.get()

    if nombre and precio and stock:
        try:
            fn.registrar_producto(nombre, float(precio), int(stock))
            messagebox.showinfo("OK", "Producto registrado")
        except:
            messagebox.showerror("Error", "Datos inválidos")
    else:
        messagebox.showwarning("Atención", "Completa todos los campos")


def mostrar_productos():
    resultado.delete("1.0", tk.END)
    for p in fn.PRODUCTOS:
        resultado.insert(tk.END, str(p) + "\n")


def crear_cliente():
    nombre = entry_cliente.get()

    if nombre:
        fn.crear_cliente(nombre)
        messagebox.showinfo("OK", "Cliente creado")
    else:
        messagebox.showwarning("Error", "Ingresa un nombre")


def mostrar_clientes():
    resultado.delete("1.0", tk.END)
    for c in fn.CLIENTES:
        resultado.insert(tk.END, str(c) + "\n")


def crear_pedido():
    cliente = entry_pedido_cliente.get()
    producto = entry_pedido_producto.get()

    fn.crear_pedido(cliente, producto)
    messagebox.showinfo("OK", "Pedido creado")


def procesar_pedido():
    fn.procesar_pedido()
    messagebox.showinfo("OK", "Pedido procesado")


def ver_historial():
    resultado.delete("1.0", tk.END)
    for h in reversed(fn.PILA_HISTORIAL):
        resultado.insert(tk.END, h + "\n")



ventana = tk.Tk()
ventana.title("Sistema de Tienda")
ventana.geometry("500x650")
ventana.configure(bg="#1e1e2f")



fuente = ("Segoe UI", 11)
color_boton = "#4CAF50"
color_secundario = "#2196F3"
color_texto = "white"


tk.Label(
    ventana,
    text="Sistema de Gestión",
    bg="#1e1e2f",
    fg="white",
    font=("Segoe UI", 16, "bold")
).pack(pady=10)



frame_prod = tk.Frame(ventana, bg="#1e1e2f")
frame_prod.pack(pady=10)

tk.Label(frame_prod, text="Productos", bg="#1e1e2f", fg="white", font=fuente).pack()

entry_nombre = tk.Entry(frame_prod, font=fuente)
entry_nombre.pack(pady=3)

entry_precio = tk.Entry(frame_prod, font=fuente)
entry_precio.pack(pady=3)

entry_stock = tk.Entry(frame_prod, font=fuente)
entry_stock.pack(pady=3)

tk.Button(frame_prod, text="Registrar Producto",
          bg=color_boton, fg=color_texto, width=25,
          command=registrar_producto).pack(pady=3)

tk.Button(frame_prod, text="Mostrar Productos",
          bg=color_secundario, fg=color_texto, width=25,
          command=mostrar_productos).pack(pady=3)


frame_cli = tk.Frame(ventana, bg="#1e1e2f")
frame_cli.pack(pady=10)

tk.Label(frame_cli, text="Clientes", bg="#1e1e2f", fg="white", font=fuente).pack()

entry_cliente = tk.Entry(frame_cli, font=fuente)
entry_cliente.pack(pady=3)

tk.Button(frame_cli, text="Crear Cliente",
          bg=color_boton, fg=color_texto, width=25,
          command=crear_cliente).pack(pady=3)

tk.Button(frame_cli, text="Mostrar Clientes",
          bg=color_secundario, fg=color_texto, width=25,
          command=mostrar_clientes).pack(pady=3)



frame_ped = tk.Frame(ventana, bg="#1e1e2f")
frame_ped.pack(pady=10)

tk.Label(frame_ped, text="Pedidos", bg="#1e1e2f", fg="white", font=fuente).pack()

entry_pedido_cliente = tk.Entry(frame_ped, font=fuente)
entry_pedido_cliente.pack(pady=3)

entry_pedido_producto = tk.Entry(frame_ped, font=fuente)
entry_pedido_producto.pack(pady=3)

tk.Button(frame_ped, text="Crear Pedido",
          bg=color_boton, fg=color_texto, width=25,
          command=crear_pedido).pack(pady=3)

tk.Button(frame_ped, text="Procesar Pedido",
          bg=color_secundario, fg=color_texto, width=25,
          command=procesar_pedido).pack(pady=3)



tk.Button(ventana, text="Ver Historial",
          bg="#f44336", fg="white", width=25,
          command=ver_historial).pack(pady=10)



resultado = tk.Text(ventana, height=10, width=60, font=("Consolas", 10))
resultado.pack(pady=10)



ventana.mainloop() 