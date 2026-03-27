class  Base_datos:
    def __init__(self):
        self.lista_animal=[]
    
    def agregar_animal(self, Objanimal):
        self.lista_animal.append(Objanimal)
    
    def mostrar_todo(self):
        if not self.lista_animal:
            print("La base de datos esta vacia")
        else:
            for i in range(len(self.lista_animal)):
                animal=self.lista_animal[i]
                print(f"Indice {i}: {animal.mostrar_info()}")
    
    def actualizar_animal(self, indice, nuevonombre):
        if 0 <= indice < len(self.lista_animal):
            animal=self.lista_animal[indice]

            animal.set_nombre(nuevonombre)

            print(f"Registro {indice} actualizado.")
        else:
            print("No existe ese indice.")
    
    def eliminar_animal(self, indice):
        if 0 <= indice < len(self.lista_animal):
            self.lista_animal.pop(indice)
            print(f"Se ha eliminado el registro del indice :{indice}")
        else:
            print("No se pudo eliminar, no existe ese indice.")


