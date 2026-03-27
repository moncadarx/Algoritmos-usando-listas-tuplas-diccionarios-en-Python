class Botella:
    def __init__(self,material,capacidad):
         self._material = material
         self._capacidad = capacidad
    # --- Getters ---
    def get_material(self):
     return self._material

    def get_capacidad(self):
     return self._capacidad

  # --- Setters ---
    def set_material(self, nuevo_material):
     self._material = nuevo_material

    def set_capacidad(self, nueva_capacidad):
     self._capacidad = nueva_capacidad

    def mostrar_info(self):
     return f"La botella de {self._material} con {self._capacidad} de capacidad."
