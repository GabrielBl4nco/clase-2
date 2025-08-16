
from Clases.animal import Animal

def main():
    # Crear una instancia de la clase Animal
    mi_mascota = Animal(
        nombre="Leon",
        peso=12.5,
        propietario="Gabriel",
        fecha_cumpleaños="2000-02-25",
        fecha_ultima_vacuna="2025-07-16"
    )

    # Mostrar los datos de la mascota
    print("Nombre:", mi_mascota.get_nombre())
    print("Peso:", mi_mascota.get_peso())
    print("Propietario:", mi_mascota.get_propietario())
    print("Fecha de cumpleaños:", mi_mascota.get_fecha_cumpleaños())
    print("Fecha de última vacuna:", mi_mascota.get_fecha_ultima_vacuna())

    # Actualizar algunos datos
    mi_mascota.set_peso(14.0)
    mi_mascota.set_fecha_ultima_vacuna("2025-08-16")

    print("\nDatos actualizados:")
    print("Nuevo peso:", mi_mascota.get_peso())
    print("Nueva fecha de última vacuna:", mi_mascota.get_fecha_ultima_vacuna())

if __name__ == "__main__":
    main()