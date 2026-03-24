from DispositivosMecatronicos.DispositivoMecatronico import DispositivoMecatronico

class Actuador(DispositivoMecatronico):
    def __init__(self, nombre, codigo, voltajeOperacion, tipoActuador, estado="Inactivo"):
        DispositivoMecatronico.__init__(self, nombre, codigo, voltajeOperacion, estado)
        self.tipoActuador = tipoActuador

    def ejecutarAccion(self):
        print("El actuador esta ejecutando una accion")

    def mostrarInformacion(self):
        DispositivoMecatronico.mostrarInformacion(self)
        print(f"Tipo de actuador: {self.tipoActuador}")