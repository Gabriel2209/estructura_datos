#Modulo de funciones 

from datetime import datetime;
import time
from collections import deque;

PRODUCTOS = []
CLIENTES = []
COLA_PEDIDOS = deque()
PILA_HISTORIAL = []

def guardar_historico(accion):
    fecha = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    PILA_HISTORIAL.append(f"[{fecha}] - {accion}")

def mostrar_historico():
    if not PILA_HISTORIAL:
        print("No hay historial")
    else:
        for accion in reversed(PILA_HISTORIAL):
            print(accion)

#-----------PRODUCTOS----------------
def registrar_producto(nombre, precio, stock):
    producto = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock
    }
    PRODUCTOS.append(producto)
    print(f"\n[!] -> El producto {nombre}, Fue Registrado exitosamente \n[!] -> con un stock de: {stock}")
    guardar_historico(f"Producto registrado: {nombre}")



def mostrar_productos():
    if not PRODUCTOS:
        print("No hay productos en este momento")
    else:
        for p in PRODUCTOS:
            print(f"{p['nombre']} | {p['precio']} | {p['stock']}")
    
def buscar_productos(nombre):
    
    for p in PRODUCTOS:
        if p['nombre'] == nombre:
            return p
    return None

#---------CLIENTES------------------
def crear_cliente(nvo_cliente):
    nombre = nvo_cliente.lower()
    cliente = {
        "id": datetime.now().strftime('%Y%H%M%S'),
        "nombre": nombre
    }
    CLIENTES.append(cliente)
    print(f"\nCliente Registrado: {nombre}")
    guardar_historico(f"Cliente registrado: [{nombre}]")



def mostrar_cliente():
    if not CLIENTES:
        print("No hay clientes")
    else:
        for cliente in CLIENTES:
            print(cliente)    

def buscar_cliente(nombre):
   for c in CLIENTES:
       if c["nombre"] == nombre.lower():
            return c
   return None
    
    
#---------PEDIDOS------------------
def crear_pedido(nombre_cliente, nombre_producto):
    cliente = buscar_cliente(nombre_cliente)
    producto = buscar_productos(nombre_producto)
    if not cliente:
        print("No existe el cliente")
        return False
    if not producto:
        print("No existe el producto")
        return False
    if producto['stock'] <= 0:
        print("No hay Stock del producto en este momeonto")
        return False
    
    pedido = {
        "id": datetime.now().strftime('%Y%H%M%S'),
        "cliente": nombre_cliente,
        "producto": nombre_producto
    }
    COLA_PEDIDOS.append(pedido)
    guardar_historico(f"Pedido Creado: {nombre_cliente} - {nombre_producto}")
    
    return True


def mostrar_cola():
    for pedido in COLA_PEDIDOS:
        print(f"Pedidos pendientes: {pedido}")
    return None

def procesar_pedido():
    if not COLA_PEDIDOS:
        print("No hay pedidos pendinetes")
        return False
    
    pedido = COLA_PEDIDOS.popleft()
    producto = buscar_productos(pedido['producto'])
    
    if producto:
        producto['stock'] -= 1
    
    #print("\n[!] - Procesando pedido: ", pedido)
    guardar_historico(f"Pedido procesado: {pedido['id']}")
    
    return True

# Pruebas #s

# crear_cliente("Omar")
# crear_cliente("Yomilca")
# crear_cliente("Tatiana")

# registrar_producto('cama',150.99,5)
# registrar_producto('colchon',100.99,5)
# registrar_producto('sabanas',50.99,5)






