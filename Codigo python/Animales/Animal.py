class Animal:
  def __init__(self,nombre):
    self._nombre=nombre

#getter
  def get_nombre(self):
    return self._nombre

#setter
  def set_nombre(self,nuevo_nombre):
    self._nombre=nuevo_nombre

  def mostrar_info(self):
    return f"El animal {self.get_nombre()} puede interactuar con otros animales porque no es salvaje."