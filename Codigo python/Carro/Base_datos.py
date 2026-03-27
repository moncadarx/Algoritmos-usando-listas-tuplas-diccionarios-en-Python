
class Base_datos:
    def __init__(self):
        self.lista_carros=[]

    def agregar_carro(self,Objc):
        self.lista_carros.append(Objc)
    
    def mostrar_todo(self):
        if not self.lista_carros:
            print("La base de datos esta vacia")
        else:
            for i in range(len(self.lista_carros)):
                print(f"[{i}] {self.lista_carros[i].mostrar_info()}")
    
    def actualizar_dato(self,indice, nuevo_modelo, nuevo_combustible):
        if 0<=indice < len(self.lista_carros):
            self.lista_carros[indice].set_modelo(nuevo_modelo)
            self.lista_carros[indice].set_combustible(nuevo_combustible)
            print(f"indice {[indice]} actualizado" )
        else:
            print("No existe ese indice")
    
    def eliminar_dato(self, indice):
        if 0<=indice < len(self.lista_carros):
            self.lista_carros.pop(indice)
            print(f"carro {indice} eliminada")
    


            
