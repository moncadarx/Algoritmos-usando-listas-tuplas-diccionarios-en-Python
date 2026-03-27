from Base_datos import Base_datos
from Plastico import BotellaP
from Vidrio import BotellasV

def mostrar_menu():
    print("\n" + "="*30)
    print("   GESTIÓN DE INVENTARIO")
    print("="*30)
    print("1. Agregar Botella de Plástico")
    print("2. Agregar Botella de Vidrio")
    print("3. Mostrar todas las botellas")
    print("4. Actualizar botella (por índice)")
    print("5. Eliminar botella (por índice)")
    print("6. Salir")
    return input("Seleccione una opción: ")

def ejecutar():
    db = Base_datos()

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            material = input("Tipo de plástico: ")
            capacidad = input("Capacidad: ")
            forma = input("Forma:")
            tapa = input("Tapa:")
            nueva_b = BotellaP(material, capacidad, forma, tapa)
            db.agregar_botella(nueva_b)
            print("Botella de plástico agregada.")

        elif opcion == "2":
            material = input("Material:")
            capacidad = input("Capacidad: ")
            diseno = input("Diseño:")
            grabado = input("Grabado:")
            nueva_b = BotellasV(material, capacidad, diseno, grabado)
            db.agregar_botella(nueva_b)
            print("Botella de vidrio agregada.")

        elif opcion == "3":
            print("\n--- INVENTARIO ACTUAL ---")
            db.mostrar_todo()

        elif opcion == "4":
            db.mostrar_todo()
            indi = int(input("Índice a actualizar: "))
            m_nuevo = input("Nuevo material: ")
            c_nueva = input("Nueva capacidad: ")
            db.actualizar_dato(indi, m_nuevo, c_nueva)

        elif opcion == "5":
            db.mostrar_todo()
            indi = int(input("Índice a eliminar: "))
            db.eliminar_dato(indi)

        elif opcion == "6":
            print("Programa Cerrado.")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    ejecutar()