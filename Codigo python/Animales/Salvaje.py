from Animal import Animal

class salvaje(Animal):
  def __init__(self,nombre,habitat):
    super().__init__(nombre)
    self._habitat=habitat

#getter
  def get_habitat(self):
    return self._habitat

#setter
  def set_habitat(self,nuevo_habitat):
    self._habitat=nuevo_habitat

  def mostrar_info(self):
    return f"El animal {self.get_nombre()} tiene instinto de supervivencia y el habitad es {self.get_habitat()}"