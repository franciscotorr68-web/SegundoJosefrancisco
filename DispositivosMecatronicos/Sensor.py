from DispositivosMecatronicos.DispositivoMecatronico import DispositivoMecatronico

class Sensor(DispositivoMecatronico):
    def __init__(self, nombre, codigo, voltajeOperacion, tipoSensor, estado="Inactivo"):
        DispositivoMecatronico.__init__(self, nombre, codigo, voltajeOperacion, estado)
        self.tipoSensor = tipoSensor

    def leerDato(self):
        print("Lectura realizada: 25°C")

    def mostrarInformacion(self):
        DispositivoMecatronico.mostrarInformacion(self)
        print(f"Tipo de sensor: {self.tipoSensor}")