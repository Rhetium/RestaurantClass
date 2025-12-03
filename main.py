import menu

def printMenu():
    print("Bienvenido al restaurante:")
    print("1. Restaurante")
    print("2. Administrador")
 
def printAdminMenu():
    print("Menú de Administrador:")
    print("Ver menues")
    print("Ver inventario de ingredientes")

    while True:
        print("Bienvendio a las opciones del menú")
        print("0. Crear menú de comida")
        print("1. Ver menu de comida") #R
        print("2. Agregar plato al menu") #C
        print("3. Eliminar plato del menu") #D
        print("4. Modificar plato del menu") #U
        admin_choice = input("Seleccione una opción de Administrador o 'b' para volver: ")
        if admin_choice.lower() == '0':
            nombreMenu = input("Ingrese el nombre del nuevo menú: ")
            nuevo_menu = menu.menu(nombreMenu)
            print(f"Menú '{nombreMenu}' creado exitosamente.")
        elif admin_choice == '1':
            if 'nuevo_menu' in locals():
                nuevo_menu.mostrar_menu()
            else:
                print("No hay ningún menú creado aún.")
        elif admin_choice == '2':
            if 'nuevo_menu' in locals():
                nombre_plato = input("Ingrese el nombre del plato a agregar: ")
                nuevo_menu.agregar_plato(nombre_plato)
                print(f"Plato '{nombre_plato}' agregado al menú.")
            else:
                print("No hay ningún menú creado aún.")
        elif admin_choice == '3':
            if 'nuevo_menu' in locals():
                nombre_plato = input("Ingrese el nombre del plato a eliminar: ")
                if nuevo_menu.eliminar_plato(nombre_plato):
                    print(f"Plato '{nombre_plato}' eliminado del menú.")
                else:
                    print(f"Plato '{nombre_plato}' no encontrado en el menú.")
            else:
                print("No hay ningún menú creado aún.")
        elif admin_choice == 'q':
            break
        else:
            print("Opción no válida. Por favor, intente de nuevo.")


while True:
    printMenu()
    choice = input("Seleccione una opción (1-2) o 'q' para salir: ")
        
    if choice == '1':
        print("Has seleccionado la opción de Restaurante.")
            # Aquí puedes agregar la lógica para la opción de Restaurante
    elif choice == '2':
        printAdminMenu()
        admin_choice = input("Seleccione una opción de Administrador o 'b' para volver: ")
    elif choice.lower() == 'q':
            print("Saliendo del programa. ¡Hasta luego!")
            break
    else:
        print("Opción no válida. Por favor, intente de nuevo.")