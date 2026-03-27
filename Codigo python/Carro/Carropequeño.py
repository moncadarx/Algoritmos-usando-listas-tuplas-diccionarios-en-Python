from Carro import Carro

class CarroPequeno(Carro):
  def __init__(self,modelo,combustible,cpuertas):
    super().__init__(modelo,combustible)
    self._cpuertas=cpuertas

# --- Getters ---
  def get_cpuertas(self):
    return self._cpuertas

# --- Setters ---
  def set_cpuertas(self, nueva_cpuertas):
    self._cpuertas = nueva_cpuertas

  def mostrar_info(self):
     info=f"{super().mostrar_info()}|Cantidad de puertas: {self._cpuertas} | Sistema de espejos: Espejos retrovisores interiores y laterales"
     return info