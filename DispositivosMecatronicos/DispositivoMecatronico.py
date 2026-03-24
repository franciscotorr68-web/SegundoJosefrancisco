class DispositivoMecatronico:
    def __init__(self, nombre, codigo, voltajeOperacion, estado="Inactivo"):
        self.nombre = nombre
        self.codigo = codigo
        self.voltajeOperacion = voltajeOperacion
        self.estado = estado

    def encender(self):
        self.estado = "Activo"

    def apagar(self):
        self.estado = "Inactivo"

    def mostrarInformacion(self):
        print(f"Dispositivo: {self.nombre}")
        print(f"Codigo: {self.codigo}")
        print(f"Voltaje de operacion: {self.voltajeOperacion}")
        print(f"Estado: {self.estado}")