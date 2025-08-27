class Vehiculo:
    def __init__(self, fechaFabri,VINchasis,VINmotor ):
        self._fechaFabri = fechaFabri
        self._VINchasis = VINchasis
        self._VINmotor = VINmotor

@property
def fechaFabri(self):
    return self._fechaFabri 
@property
def VINchasis(self):
    return self._VINchasis

@property
def VINmotor(self):
    return self._VINmotor

@fechaFabri.setter
def fechaFabri(self,fechaFabrinew):
    self._fechaFabri = fechaFabrinew
    
@VINchasis.setter
def VINchasis(self,VINchasisnew):
    self._VINchasis = VINchasisnew
    
@VINmotor.setter
def VINmotor(self,VINmotornew):
    self._VINmotor = VINmotornew
    
    
