# operacionordenacion.py
from datos import Alumno

class MetodosOrdenamiento:
    def __init__(self, tamaño):
        self.tamaño = tamaño

    def insertar(self):
        vector = []

        contador = 0
        while contador < self.tamaño:
            matricula = int(input("Dame tu matricula: "))
            nombre = input("Dame nombre:")
            carrera = input("Dame carrera:")
            edad = int(input("Dame tu edad"))

            vector.append(Alumno(matricula, nombre, carrera, edad))

            contador += 1
        return vector

    def imprimir(self, v):
        i = 0
        while i < self.tamaño:
            print("Matricula: ", v[i].matricula)
            print("Nombre: ", v[i].nombre)
            print("Carrera: ", v[i].carrera)
            print("Edad", v[i].edad)
            i += 1

    def burbuja(self, v):
        i = 0
        while i < len(v):
            j = 0
            while j < len(v):
                if v[i].nombre > v[j].nombre:
                    v[j].matricula, v[i].matricula = v[i].matricula, v[j].matricula
                    v[j].nombre, v[i].nombre = v[i].nombre, v[j].nombre
                    v[j].carrera, v[i].carrera = v[i].carrera, v[j].carrera
                    v[j].edad, v[i].edad = v[i].edad, v[j].edad
                j += 1
            i += 1
        return v
