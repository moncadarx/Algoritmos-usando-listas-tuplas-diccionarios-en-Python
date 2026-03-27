from Botella import Botella

class BotellaP(Botella):
   def __init__(self, material, capacidad ,forma, tapa):
      super().__init__(material, capacidad)
      self._forma = forma
      self._tapa = tapa
# --- Getters ---
   def get_forma(self):
    return self._forma

   def get_tapa(self):
    return self._tapa
# --- Setters ---
   def set_forma(self, nueva_forma):
    self._forma = nueva_forma

   def set_tapa(self, nueva_tapa):
    self._tapa = nueva_tapa

   def mostrar_info(self):
        info = f"{super().mostrar_info()} | Forma: {self._forma} | Tapa: {self._tapa}"
        return info