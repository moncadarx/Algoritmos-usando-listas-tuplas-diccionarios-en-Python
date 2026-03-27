from Carro import Carro 

class CarroGrande(Carro):
    def __init__(self,modelo,combustible,cpasajeros):
      super().__init__(modelo,combustible)
      self._cpasajeros=cpasajeros

# --- Getters ---
    def get_cpasajeros(self):
     return self._cpasajeros

# --- Setters ---
    def set_cpasajeros(self, nueva_cpasajeros):
     self._cpasajeros = nueva_cpasajeros

    def mostrar_info(self):
     info=f"{super().mostrar_info()}|Capacidad de pasajeros: {self._cpasajeros} |  Climatizacion: Aire acondicionado"
     return info