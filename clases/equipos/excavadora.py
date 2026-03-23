from clases.base.equipo_construccion import EquipoConstruccion

class Excavadora(EquipoConstruccion):

    def __init__(self, nombre, codigo, peso, estado, capacidadCuchara):
        super().__init__(nombre, codigo, peso, estado)
        self.capacidadCuchara = capacidadCuchara
        
    def excavar(self):
        print("La excavadora está realizando excavación")

    def mostrarInformacion(self):
        super().mostrarInformacion()
        print(f"Capacidad de cuchara: {self.capacidadCuchara} m3")