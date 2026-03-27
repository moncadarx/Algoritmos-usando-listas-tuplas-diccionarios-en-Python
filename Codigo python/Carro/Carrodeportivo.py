from Carro import Carro

class CarroDeportivo(Carro):
  def __init__(self,modelo,combustible,motor,color):
    super().__init__(modelo,combustible)
    self._motor=motor
    self._color=color

  # --- Getters ---
  def get_motor(self):
    return self._motor

  def get_color(self):
    return self._color
# --- Setters ---
  def set_motor(self, nuevo_motor):
    self._motor = nuevo_motor

  def set_color(self, nuevo_color):
    self._color = nuevo_color

  def mostrar_info(self):
     info=f"{super().mostrar_info()}|Motor del carro: {self._motor} | Color de carro: {self._color} | Aceleracion: 0 a 100 km/h en 3 seg"
     return info
