from clases.equipos.excavadora import Excavadora
from clases.equipos.grua import Grua

def main():
    excavadora = Excavadora("Excavadora", "EC001", 18000, "Inactivo", 1.5)
    grua = Grua("Grúa Torre", "EC002", 12000, "Inactivo", 60)

    excavadora.activar()
    grua.activar()

    print("\n")
    excavadora.excavar()
    grua.levantarCarga()

    print("\n")
    excavadora.mostrarInformacion()
    print()
    grua.mostrarInformacion()

    print("\n")
    excavadora.detener()
    grua.detener()


if __name__ == "__main__":
    main()