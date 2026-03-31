import funciones as fn

while True:
    print("***[!] Menu Principal [!]***")
    print("[1] -> Productos")
    print("[2] -> Clientes")
    print("[3] -> Pedidos")
    print("[4] -> Auditoria")
    print("[5] -> Salir")
    
    
    op_menu = input("\nOpcion: ")
    
    if op_menu == "1":
        op_submenu = ""
        while op_submenu != "4":
            print("[1] -> Registrar Producto")
            print("[2] -> Buscar Producto")
            print("[3] -> Mostrar todos los Productos")
            print("[4] -> Salir al menu principal")
            op_submenu = input("\nOpcion:")
            
    elif op_menu == "5":
        print("[!] Estas saliendo....")
        break
    