from Animal import Animal

class insectos(Animal):
  def __init__(self,nombre, dieta):
    super().__init__(nombre)
    self._dieta=dieta

#getter
  def get_dieta(self):
    return self._dieta

#setter
  def set_dieta(self, nueva_dieta):
    self._dieta=nueva_dieta

  def mostrar_info(self):
    return f"{super().get_nombre()}no descansa pero entran en estados de inactividad (letargo) y su dieta es de {self.get_dieta()} "