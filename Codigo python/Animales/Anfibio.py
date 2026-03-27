from Animal import Animal

class anfibio(Animal):
  def __init__(self,nombre,tamano):
    super().__init__(nombre)
    self._tamano=tamano

#getter
  def get_tamano(self):
    return self._tamano

#setter
  def set_tamano(self, nuevo_tamano):
    self._tamano=nuevo_tamano

  def mostrar_info(self):
    return f"{super().get_nombre()} se mueve gracias a su aleta y cola y su tamaño es {self.get_tamano()}"