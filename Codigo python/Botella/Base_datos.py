class Base_datos:
    def __init__(self):
        self.lista_botellas=[]

    def agregar_botella(self,Objb):
        self.lista_botellas.append(Objb)
    
    def mostrar_todo(self):
        if not self.lista_botellas:
            print("La base de datos esta vacia")
        else:
            for i in range(len(self.lista_botellas)):
                print(f"[{i}] {self.lista_botellas[i].mostrar_info()}")
    
    def actualizar_dato(self,indice, nuevo_material, nueva_capacidad):
        if 0<=indice < len(self.lista_botellas):
            self.lista_botellas[indice].set_material(nuevo_material)
            self.lista_botellas[indice].set_capacidad(nueva_capacidad)
            print(f"indice {[indice]} actualizado" )
        else:
            print("No existe ese indice")
    
    def eliminar_dato(self, indice):
        if 0<=indice < len(self.lista_botellas):
            eliminado=self.lista_botellas.pop(indice)
            print(f"botella {indice} eliminada")
    


            
