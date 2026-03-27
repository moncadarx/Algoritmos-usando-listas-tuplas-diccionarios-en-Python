from Base_datos import Base_datos
from Domestico import domesticos 
from Salvaje import salvaje
from Anfibio import anfibio
from Insecto import insectos
from Ave import ave


db = Base_datos()

def menu():
    
    continuar=True

    while continuar:
 
        print("\n" + "="*30)
        print("   GESTIÓN DE INVENTARIO")
        print("="*30)
        print("1. Agregar Domestico")
        print("2. Agregar Salvaje")
        print("3. Agregar Anfibio")
        print("4. Agregar Insecto")
        print("5. Agregar Ave")
        print("6. Mostrar todos los animales ")
        print("7. Actualizar animal (por indice)")
        print("8. Eliminar animal (por indice)")
        print("9. Salir")
        
        opcion = input("\nInserte la opcion: ")


        if opcion == "1":
            nombre = input("Nombre: ")
            color = input("Color: ")
            nuevo_ad = domesticos(nombre, color)
            db.agregar_animal(nuevo_ad)
            print("Animal domestico agregado.")

        elif opcion == "2":
            nombre = input("Nombre: ")
            habitat = input("Habitat: ")
            nuevo_as = salvaje(nombre, habitat)
            db.agregar_animal(nuevo_as)
            print("Animal salvaje agregado")
        
        elif opcion == "3":
            nombre = input("Nombre: ")
            tamano = input("Tamaño: ")
            nuevo_aa = anfibio(nombre, tamano )
            db.agregar_animal(nuevo_aa)
            print("Animal anfibio agregado")
        
        elif opcion == "4":
            nombre = input("Nombre: ")
            dieta = input("Dieta: ")
            nuevo_ai = insectos(nombre, dieta )
            db.agregar_animal(nuevo_ai)
            print("Animal Insecto agregado")
        
        elif opcion == "5":
            nombre = input("Nombre: ")
            edad = input("Edad: ")
            nuevo_aave = ave(nombre, edad )
            db.agregar_animal(nuevo_aave)
            print("Animal ave agregado")

        elif opcion == "6":
            print("\n--- INVENTARIO ACTUAL ---")
            db.mostrar_todo()

        elif opcion == "7":
            db.mostrar_todo()
            indi = int(input("Indice a actualizar: "))
            nom_nuevo = input("Nuevo nombre: ")
            db.actualizar_animal(indi, nom_nuevo)

        elif opcion == "8":
            db.mostrar_todo()
            indi = int(input("Indice a eliminar: "))
            db.eliminar_animal(indi)

        elif opcion == "9":
            print("Programa Terminado")
            break
        else:
            print("Ingrese una opcion valida")

if __name__ == "__main__":
    menu()