from store.inventory import Inventario
import os 

if __name__ == "__main__":
    inventario = Inventario()
    inventario.cargar_inventario()
    while True:
        print("\n--- Sistema de inventario ---")
        print("0. Cargar datos")
        print("1. Guardar inventario")
        print("2. Agregar producto")
        print("3. Mostrar inventario")
        print("4. Mostrar inventario con bajo stock")
        print("5. Reabastecer producto")
        print("6. Eliminar producto")
        print("7. Limpiar")
        print("8. Salir")
        print("9. Definir nombre del negocio")
        opcion = input("Selecciona una opción: ")
        if opcion == "0":
            inventario.cargar_inventario()
        elif opcion == "1":
            inventario.guardar_inventario()
        elif opcion == "2":
            print("\nCreando producto en el inventario...")
            name = input("\tNombre del producto: ")
            price = float(input("\tPrecio del producto: "))
            stock = int(input("\tUnidades del producto: "))
            inventario.crear_producto(name, price, stock)
        elif opcion == "3":
            inventario.mostrar_inventario()
        elif opcion == "4":
            inventario.mostrar_inventario(low_stock=True)
        elif opcion == "5":
            inventario.mostrar_inventario()
            name = input("\n\tNombre del producto a reabastecer: ")
            units = int(input("\tUnidades a agregar del producto: "))
            inventario.reabastecer_producto(name, units)
        elif opcion == "6":
            inventario.mostrar_inventario()
            name = input("\n\tNombre del producto a eliminar: ")
            inventario.eliminar_producto(name)
        elif opcion == "7":
            if os.name == "nt":
                os.system("cls")
            else:
                os.system("clear")
        elif opcion == "8":
            # Salir
            print("Programa finalizado")
            del inventario
            break
        elif opcion == "9":
            name = input("\n\tNombre del negocio: ")
            inventario.set_store_name(name)
        else:
            print("Opción no válida")
