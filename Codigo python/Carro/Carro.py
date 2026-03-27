class Carro:
  def __init__(self, modelo, combustible):
    self._modelo=modelo
    self._combustible=combustible

#GET
  def get_modelo(self):
    return self._modelo

  def get_combustible(self):
    return self._combustible

#SET
  def set_modelo(self,nuevo_modelo):
    self._modelo=nuevo_modelo

  def set_combustible(self,nuevo_combustible):
    self._combustible=nuevo_combustible

  def mostrar_info(self):
    return f"Modelo del carro: {self.get_modelo()} | Tipo de combustible: {self.get_combustible()} | el carro cuenta con seguridad AIR BAG y freno ABS."
