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

# registrar_producto('cama',150.99,5)
# registrar_producto('colchon',100.99,5)
# registrar_producto('sabanas',50.99,5)

def mostrar_productos():
    if not PRODUCTOS:
        print("No hay productos en este momento")
    else:
        for p in PRODUCTOS:
            print(p)
    
def buscar_productos(nombre):
    
    for p in PRODUCTOS:
        if p['nombre'] == nombre:
            return print(f"\nResultados: \n{p}")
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

# crear_cliente("Omar")
# crear_cliente("Yomilca")
# crear_cliente("Tatiana")

def mostrar_cliente():
    if not CLIENTES:
        print("No hay clientes")
    else:
        for cliente in CLIENTES:
            print(cliente)    

def buscar_cliente(nombre):
   resultado = ''
   for c in CLIENTES:
       if c["nombre"] == nombre.lower():
            resultado = c
    
   if resultado != "":
        return print(f"\nClinete encontado \nResultados : {resultado}")
   else :
       return print("\n[!]-No se encontro el cliente-[!]")
    
#---------PEDIDOS------------------
def crear_pedido(nombre_cliente, nombre_producto):
    cliente = buscar_cliente(nombre_cliente)
    producto = buscar_productos(nombre_producto)
    
    if not cliente:
        print("No existe el cliente")
        return
    if not producto:
        print("No existe el producto")
        return
    if producto['stock'] <= 0:
        print("No hay Stock del producto en este momeonto")
        return
    
    pedido = {
        "id": datetime.now().strftime('%Y%H%M%S'),
        "cliente": nombre_cliente,
        "producto": nombre_producto
    }
    COLA_PEDIDOS.append(pedido)
    guardar_historico(f"Pedido Creado: {nombre_cliente} - {nombre_producto}")

# crear_pedido('Omar', 'colchon')
# time.sleep(1)
# crear_pedido('Tatiana', 'Cama')
# time.sleep(1)
# crear_pedido('Yomilca', 'Sabanas')


def procesar_pedido():
    if not COLA_PEDIDOS:
        print("No hay pedidos pendinetes")
        return
    
    pedido = COLA_PEDIDOS.popleft()
    producto = buscar_productos(pedido['producto'])
    
    if producto:
        producto['stock'] -= 1
    
    print("\n[!] - Procesando pedido: ", pedido)
    guardar_historico(f"Pedido procesado: {pedido['id']}")

# Pruebas #s
#print(CLIENTES)
# print('[!] -> Cola de pedidos \n',COLA_PEDIDOS)
# print('\n[!] -> Lista de productos: \n',PRODUCTOS)
# procesar_pedido()
# procesar_pedido()
# print('\n[!] -> cola de pedidos: \n',COLA_PEDIDOS)
# print('\n[!] -> Lista de productos: \n',PRODUCTOS)
#mostrar_historico()
