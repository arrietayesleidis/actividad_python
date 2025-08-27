from Clases.Vehiculo import Vehiculo
class Automovil(Vehiculo):
    def __init__(self, marca:str, modelo:str, precio:int, fechaFabri:str, VINchasis:str, VINmotor:str):
        super().__init__(fechaFabri, VINchasis, VINmotor)
        self._marca = marca
        self._modelo = modelo
        self._precio = precio

    @property
    def marca(self):
        return self._marca

    @property
    def modelo(self):
        return self._modelo

    @property
    def precio(self):
        return self._precio


    @marca.setter
    def marca(self, newmarca:str):
        self._marca = newmarca

    @modelo.setter
    def modelo(self, newmodelo:str):
        self._modelo = newmodelo

    @precio.setter
    def precio(self, newprecio:int):
        self._precio = newprecio   


    def mostrarDatos(self):
        return (
            f"\nMarca: {self._marca}"
            f"\nModelo: {self._modelo}"
            f"\nPrecio: {self._precio}"
            f"\nFecha de fabricación: {self._fechaFabri}"
            f"\nVIN motor: {self._VINmotor}"
            f"\nVIN chasis: {self._VINchasis}"
        )
