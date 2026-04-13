import tkinter as tk
from tkinter import ttk, messagebox
import funciones as fn



def placeholder(entry, texto):
    entry.insert(0, texto)
    entry.config(fg="gray")

    def on_focus(e):
        if entry.get() == texto:
            entry.delete(0, tk.END)
            entry.config(fg="#e2e8f0")

    def on_blur(e):
        if entry.get() == "":
            entry.insert(0, texto)
            entry.config(fg="gray")

    entry.bind("<FocusIn>", on_focus)
    entry.bind("<FocusOut>", on_blur)



def boton_moderno(parent, texto, color, comando):
    btn = tk.Button(parent, text=texto, bg=color, fg="white",
                    activebackground="#1e293b", relief="flat", bd=0,
                    padx=10, pady=6, command=comando, cursor="hand2")

    def hover(e): btn.config(bg="#334155")
    def leave(e): btn.config(bg=color)

    btn.bind("<Enter>", hover)
    btn.bind("<Leave>", leave)

    return btn



def limpiar(*entries):
    for e in entries:
        e.delete(0, tk.END)



def ordenar_tabla(tabla, col, reverse):
    data = [(tabla.set(k, col), k) for k in tabla.get_children("")]
    data.sort(reverse=reverse)

    for index, (val, k) in enumerate(data):
        tabla.move(k, "", index)

    tabla.heading(col, command=lambda: ordenar_tabla(tabla, col, not reverse))



def registrar_producto():
    try:
        fn.registrar_producto(
            entry_nombre.get(),
            float(entry_precio.get()),
            int(entry_stock.get())
        )
        actualizar_tabla_productos()
        limpiar(entry_nombre, entry_precio, entry_stock)
    except:
        messagebox.showerror("Error", "Datos inválidos")

def eliminar_producto():
    seleccionado = tabla_productos.selection()
    if not seleccionado:
        return
    index = tabla_productos.index(seleccionado)
    del fn.PRODUCTOS[index]
    actualizar_tabla_productos()

def seleccionar_producto(event):
    seleccionado = tabla_productos.selection()
    if seleccionado:
        valores = tabla_productos.item(seleccionado)["values"]
        limpiar(entry_nombre, entry_precio, entry_stock)
        entry_nombre.insert(0, valores[0])
        entry_precio.insert(0, valores[1])
        entry_stock.insert(0, valores[2])

def crear_cliente():
    nvo_cliente = entry_cliente.get().lower()
    if nvo_cliente:
        fn.crear_cliente(nvo_cliente)
        actualizar_tabla_clientes()
        limpiar(entry_cliente)
    else:
        messagebox.showwarning("Aviso", "Ingrese el nombre del cliente.")

def eliminar_cliente():
    seleccionado = tabla_clientes.selection()
    if not seleccionado:
        return
    index = tabla_clientes.index(seleccionado)
    del fn.CLIENTES[index]
    actualizar_tabla_clientes()

def seleccionar_cliente(event):
    seleccionado = tabla_clientes.selection()
    if seleccionado:
        valores = tabla_clientes.item(seleccionado)["values"]
        limpiar(entry_cliente)
        entry_cliente.insert(0, valores[1])

def crear_pedido():
    ok = fn.crear_pedido(
            entry_pc.get().lower(),
            entry_pp.get().lower()
        )
    if ok:
        actualizar_tabla_pedidos()
        limpiar(entry_pc, entry_pp)
        messagebox.showinfo("Ok", "Pedido Creado")
    else:
        messagebox.showerror("Error", "No se pudo crear el pedido.")

    

def eliminar_pedido():
    seleccionado = tabla_pedidos.selection()
    if not seleccionado:
        return
    item = seleccionado[0]
    index = tabla_pedidos.index(item)
    pedido = list(fn.COLA_PEDIDOS)[index]
    fn.COLA_PEDIDOS.remove(pedido)
    actualizar_tabla_pedidos()

def seleccionar_pedido(event):
    seleccionado = tabla_pedidos.selection()
    if seleccionado:
        valores = tabla_pedidos.item(seleccionado)["values"]
        limpiar(entry_pc, entry_pp)
        entry_pc.insert(0, valores[1])
        entry_pp.insert(0, valores[2])

def procesar_pedido():
    ok = fn.procesar_pedido()
    if ok:
        actualizar_tabla_pedidos()
        messagebox.showinfo("Ok", "Pedido procesado")
    else:
        messagebox.showwarning("Aviso", "No hay pedidos")

def actualizar_tabla_productos():
    tabla_productos.delete(*tabla_productos.get_children())
    for p in fn.PRODUCTOS:
        tabla_productos.insert("", "end", values=(p["nombre"], p["precio"], p["stock"]))

def actualizar_tabla_clientes():
    tabla_clientes.delete(*tabla_clientes.get_children())
    for c in fn.CLIENTES:
        tabla_clientes.insert("", "end", values=(c["id"], c["nombre"]))

def actualizar_tabla_pedidos():
    tabla_pedidos.delete(*tabla_pedidos.get_children())
    for p in fn.COLA_PEDIDOS:
        tabla_pedidos.insert("", "end", values=(p["id"], p["cliente"], p["producto"]))

def actualizar_historial():
    tabla_historial.delete(*tabla_historial.get_children())
    for h in reversed(fn.PILA_HISTORIAL):
        tabla_historial.insert("", "end", values=(h,))



ventana = tk.Tk()
ventana.title("sistema de gestion de pedidos")
ventana.geometry("900x600")
ventana.configure(bg="#020617")



style = ttk.Style()
style.theme_use("clam")

style.configure("Treeview",
    background="#020617",
    foreground="white",
    fieldbackground="#020617",
    rowheight=25)

style.configure("Treeview.Heading",
    background="#1e293b",
    foreground="white",
    relief="flat",
    font=("Segoe UI", 10, "bold"),
    padding=5)

style.map("Treeview.Heading",
    background=[("active", "#334155")])



tabs = ttk.Notebook(ventana)
tabs.pack(fill="both", expand=True)



tab_prod = tk.Frame(tabs, bg="#020617")
tabs.add(tab_prod, text="Productos")

entry_nombre = tk.Entry(tab_prod, bg="#334155", fg="white", relief="flat")
entry_nombre.pack(pady=5)
placeholder(entry_nombre, "Nombre del producto")

entry_precio = tk.Entry(tab_prod, bg="#334155", fg="white", relief="flat")
entry_precio.pack(pady=5)
placeholder(entry_precio, "Precio")

entry_stock = tk.Entry(tab_prod, bg="#334155", fg="white", relief="flat")
entry_stock.pack(pady=5)
placeholder(entry_stock, "Stock")

boton_moderno(tab_prod, "Registrar", "#22c55e", registrar_producto).pack(pady=5)
boton_moderno(tab_prod, "Eliminar", "#ef4444", eliminar_producto).pack(pady=5)

tabla_productos = ttk.Treeview(tab_prod, columns=("Nombre","Precio","Stock"), show="headings")
for col in ("Nombre","Precio","Stock"):
    tabla_productos.heading(col, text=col, command=lambda c=col: ordenar_tabla(tabla_productos, c, False))

tabla_productos.pack(fill="both", expand=True)
tabla_productos.bind("<<TreeviewSelect>>", seleccionar_producto)



tab_cli = tk.Frame(tabs, bg="#020617")
tabs.add(tab_cli, text="Clientes")

entry_cliente = tk.Entry(tab_cli, bg="#334155", fg="white", relief="flat")
entry_cliente.pack(pady=5)
placeholder(entry_cliente, "Nombre del cliente")

boton_moderno(tab_cli, "Crear", "#22c55e", crear_cliente).pack(pady=5)
boton_moderno(tab_cli, "Eliminar", "#ef4444", eliminar_cliente).pack(pady=5)

tabla_clientes = ttk.Treeview(tab_cli, columns=("ID","Nombre"), show="headings")
for col in ("ID","Nombre"):
    tabla_clientes.heading(col, text=col, command=lambda c=col: ordenar_tabla(tabla_clientes, c, False))

tabla_clientes.pack(fill="both", expand=True)
tabla_clientes.bind("<<TreeviewSelect>>", seleccionar_cliente)



tab_ped = tk.Frame(tabs, bg="#020617")
tabs.add(tab_ped, text="Pedidos")

entry_pc = tk.Entry(tab_ped, bg="#334155", fg="white", relief="flat")
entry_pc.pack(pady=5)
placeholder(entry_pc, "Cliente")

entry_pp = tk.Entry(tab_ped, bg="#334155", fg="white", relief="flat")
entry_pp.pack(pady=5)
placeholder(entry_pp, "Producto")

boton_moderno(tab_ped, "Crear Pedido", "#22c55e", crear_pedido).pack(pady=5)
boton_moderno(tab_ped, "Procesar", "#3b82f6", procesar_pedido).pack(pady=5)
boton_moderno(tab_ped, "Eliminar", "#ef4444", eliminar_pedido).pack(pady=5)

tabla_pedidos = ttk.Treeview(tab_ped, columns=("ID","Cliente","Producto"), show="headings")
for col in ("ID","Cliente","Producto"):
    tabla_pedidos.heading(col, text=col, command=lambda c=col: ordenar_tabla(tabla_pedidos, c, False))

tabla_pedidos.pack(fill="both", expand=True)
tabla_pedidos.bind("<<TreeviewSelect>>", seleccionar_pedido)



tab_hist = tk.Frame(tabs, bg="#020617")
tabs.add(tab_hist, text="Historial")

boton_moderno(tab_hist, "Actualizar", "#ef4444", actualizar_historial).pack(pady=5)

tabla_historial = ttk.Treeview(tab_hist, columns=("Accion",), show="headings")
tabla_historial.heading("Accion", text="Acción")

tabla_historial.pack(fill="both", expand=True)



ventana.mainloop()