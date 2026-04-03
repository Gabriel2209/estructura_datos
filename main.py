import funciones as fn
import time

while True:
    print("\n***[!] Menu Principal [!]***")
    print("[1] -> Productos")
    print("[2] -> Clientes")
    print("[3] -> Pedidos")
    print("[4] -> Auditoria")
    print("[5] -> Salir")

    op_menu = input("\nOpcion: ")

    if op_menu == "1":

        op_submenu = ""

        while op_submenu != "4":
            print("\n[!] MENU DE PRODUCTOS [!]")
            print("[1] -> Registrar Producto")
            print("[2] -> Buscar Producto")
            print("[3] -> Mostrar todos los Productos")
            print("[4] -> Salir al menu principal")
            op_submenu = input("\nOpcion: ")

            if op_submenu == "1":
                fn.registrar_producto(
                    input("Ingrese el nombre del producto: ").lower(),
                    float(input("Intrese el precio del producto: ")),
                    int(input("ingrese la cantida para Stock: ")),
                )
            elif op_submenu == "2":
                fn.buscar_productos(input("Ingrese el nombre del producto a Buscar: "))
            elif op_submenu == "3":
                fn.mostrar_productos()

            elif op_submenu == "4":
                print("[!] Saliendo al menu principal....")
                time.sleep(1)
                break
    elif op_menu == "2":
        op_submenu = ""
        while op_submenu != "4":
            print("\n[!] MENU DE CLIENTES [!]")
            print("[1] -> Registrar Cliente")
            print("[2] -> Buscar Cliente")
            print("[3] -> Mostrar todos los Clientes")
            print("[4] -> Salir al menu principal")
            op_submenu = input("\nOpcion: ")

            if op_submenu == "1":
                fn.crear_cliente(input("Ingrese el Nombre del cliente: "))
            elif op_submenu == "2":
                fn.buscar_cliente(input("Ingrese el nombre del cliente: "))
            elif op_submenu == "3":
                fn.mostrar_cliente()
            elif op_submenu == "4":
                print("[!] Saliendo al menu principal....")
                time.sleep(1)
                break
    elif op_menu == "3":
        op_submenu = ""
        while op_submenu != "4":
            print("\n[!] MENU DE PEDIDOS [!]")
            print("[1] -> Crear Pedido")
            print("[2] -> Procesar Pedido")
            print("[3] -> Mostrar pedidos pendientes")
            print("[4] -> Salir al menu principal")
            op_submenu = input("\nOpcion: ")

            if op_submenu == "1":
                fn.crear_pedido(
                    input("Ingrese el Nombre del cliente: "),
                    input("Ingrese el Nombre del Producto: "),
                )
            elif op_submenu == "2":
                fn.procesar_pedido()
            elif op_submenu == "3":
                fn.mostrar_cola()
            elif op_submenu == "4":
                print("[!] Saliendo al menu principal....")
                time.sleep(1)
                break
    elif op_menu == "4":
        op_submenu = ""
        while op_submenu != "3":
            print("\n[!] MENU DE AUDITORIA [!]")
            print("[1] -> Mostrar Historia")
            print("[2] -> Salir al menu principal")
            op_submenu = input("\nOpcion: ")

            if op_submenu == "1":
                fn.mostrar_historico()
            elif op_submenu == "2":
                print("[!] Saliendo al menu principal....")
                time.sleep(1)
                break

    elif op_menu == "5":
        print("[!] Estas saliendo....")
        time.sleep(2)
        break
