from Animal import Animal

class domesticos(Animal):
  def __init__(self,nombre,color):
    super().__init__(nombre)
    self._color=color

#getter
  def get_color(self):
    return self._color

#setter
  def set_color(self,nuevo_color):
    self._color=nuevo_color

  def mostrar_info(self):
    return f"{super().mostrar_info()} se alimenta de forraje(heno y paja) y es de color {self.get_color()}."