from DispositivosMecatronicos.Sensor import Sensor
from DispositivosMecatronicos.Actuador import Actuador

def main():
    sensor1 = Sensor("Sensor de temperatura", "D001", "5V", "Temperatura")
    actuador1 = Actuador("Motor electrico", "D002", "24V", "Motor")

    sensor1.encender()
    sensor1.mostrarInformacion()
    sensor1.leerDato()
    print()

    actuador1.encender()
    actuador1.mostrarInformacion()
    actuador1.ejecutarAccion()

if __name__ == "__main__":
    main()