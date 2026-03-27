from Animal import Animal

class ave(Animal):
  def __init__(self,nombre,edad):
    super().__init__(nombre)
    self._edad=edad

#getter
  def get_edad(self):
    return self._edad

#setter
  def set_edad(self, nueva_edad):
    self._edad=nueva_edad

  def mostrar_info(self):
    return f"{super().get_nombre()} vive hasta {self.get_edad()} años "