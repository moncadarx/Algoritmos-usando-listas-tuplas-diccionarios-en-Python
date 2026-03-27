from Botella import Botella

class BotellasV(Botella):
   def __init__(self,material,capacidad,diseno,grabados):
      super().__init__(material, capacidad)
      self._diseno=diseno
      self._grabados=grabados
# --- Getters ---
   def get_diseno(self):
    return self._diseno

   def get_grabados(self):
    return self._grabados
# --- Setters ---
   def set_diseno(self, nuevo_diseno):
    self._diseno = nuevo_diseno

   def set_grabados(self, nuevo_grabados):
    self._grabados = nuevo_grabados

   def mostrar_info(self):
        info = f"{super().mostrar_info()}| Diseño: {self._diseno} | Grabados: {self._grabados}"
        return info