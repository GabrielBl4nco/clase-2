class Animal:
    def __init__(self, nombre, peso, propietario, fecha_cumpleaños, fecha_ultima_vacuna):
        self._nombre = nombre
        self._peso = peso
        self._propietario = propietario
        self._fecha_cumpleaños = fecha_cumpleaños
        self._fecha_ultima_vacuna = fecha_ultima_vacuna

    # Métodos GET
    def get_nombre(self):
        return self._nombre

    def get_peso(self):
        return self._peso

    def get_propietario(self):
        return self._propietario

    def get_fecha_cumpleaños(self):
        return self._fecha_cumpleaños

    def get_fecha_ultima_vacuna(self):
        return self._fecha_ultima_vacuna

    # Métodos SET
    def set_nombre(self, nombre):
        self._nombre = nombre

    def set_peso(self, peso):
        self._peso = peso

    def set_propietario(self, propietario):
        self._propietario = propietario

    def set_fecha_cumpleaños(self, fecha_cumpleaños):
        self._fecha_cumpleaños = fecha_cumpleaños

    def set_fecha_ultima_vacuna(self, fecha_ultima_vacuna):
        self._fecha_ultima_vacuna = fecha_ultima_vacuna