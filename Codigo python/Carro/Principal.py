from Base_datos import Base_datos
from Carrodeportivo import CarroDeportivo
from Carropequeño import CarroPequeno
from Carrogrande import CarroGrande

def mostrar_menu():
    print("\n" + "="*30)
    print("   GESTIÓN DE INVENTARIO")
    print("="*30)
    print("1. Agregar Carro deportivo")
    print("2. Agregar Carro grande")
    print("3. Agregar Carro pequeño")
    print("4. Mostrar todos los carros")
    print("5. Actualizar carro (por índice)")
    print("6. Eliminar carro (por índice)")
    print("7. Salir")
    return input("Seleccione una opción: ")

def ejecutar():
    db = Base_datos()

    while True:
        opcion = mostrar_menu()

        if opcion == "1":
            modelo = input("Modelo: ")
            combustible = input("Combustible: ")
            motor = input("Motor:")
            color = input("Color:")
            nuevo_c = CarroDeportivo(modelo, combustible, motor, color)
            db.agregar_carro(nuevo_c)
            print("Carro deportivo agregado.")

        elif opcion == "2":
            modelo = input("Modelo:")
            combustible = input("combustible: ")
            cpasajeros = input("Cantidad de pasajeros:")
            nuevo_c = CarroGrande(modelo, combustible, cpasajeros)
            db.agregar_carro(nuevo_c)
            print("Carro grande agregado")
        
        elif opcion == "3":
            modelo = input("Modelo:")
            combustible = input("combustible: ")
            cpuertas = input("Cantidad de puertas:")
            nuevo_c = CarroPequeno(modelo, combustible, cpuertas)
            db.agregar_carro(nuevo_c)
            print("Carro pequeño agregado")

        elif opcion == "4":
            print("\n--- INVENTARIO ACTUAL ---")
            db.mostrar_todo()

        elif opcion == "5":
            db.mostrar_todo()
            indi = int(input("Índice a actualizar: "))
            m_nuevo = input("Nuevo modelo: ")
            c_nueva = input("Nuevo combustible: ")
            db.actualizar_dato(indi, m_nuevo, c_nueva)

        elif opcion == "6":
            db.mostrar_todo()
            indi = int(input("Índice a eliminar: "))
            db.eliminar_dato(indi)

        elif opcion == "7":
            print("Programa Cerrado.")
            break
        else:
            print("Opción no válida, intente de nuevo.")

if __name__ == "__main__":
    ejecutar()