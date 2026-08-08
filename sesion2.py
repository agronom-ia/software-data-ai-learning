MENSAJE = "Versión desde feature"
# Archivo con la clase Finca y Parcela básico en POO
class Finca:
    def __init__(self, nombre, ubicacion, area_finca, propietario):
        if (isinstance(nombre, str) and 
            nombre.strip() and
            isinstance(ubicacion, str) and
            ubicacion.strip() and
            isinstance(propietario, str) and
            propietario.strip()):

            if isinstance(area_finca, (int, float)):
                if area_finca > 0:
                    self.nombre = nombre
                    self.ubicacion = ubicacion
                    self.area_finca = float(area_finca)
                    self.propietario = propietario
                    self.parcelas = []
                else:
                    raise ValueError("El área de la finca debe ser un número positivo")
            else:
                raise TypeError("El área de la finca debe ser un número positivo")
        else:
            raise ValueError("Valores inválidos para la finca")

    def agregar_parcela(self, parcela):
        if isinstance(parcela, Parcela):
            if self.calcular_area_parcelada_total() + parcela.area <= self.area_finca:
                self.parcelas.append(parcela)
            else:
                raise ValueError("No se puede agregar la parcela, excede el área de la finca")
        else:
            raise TypeError("La parcela debe ser una instancia de la clase Parcela")

    def calcular_area_parcelada_total(self):
        return sum(parcela.area for parcela in self.parcelas)

    def calcular_produccion_total(self):
        return sum(parcela.calcular_produccion_total() for parcela in self.parcelas)

    def parcela_mayor_produccion(self):
        if not self.parcelas:
            return None
        return max(self.parcelas, key=lambda parcela: parcela.calcular_produccion_total())
        
class Parcela:
    def __init__(self, nombre, cultivo, area):
        if (isinstance(nombre, str) and 
            nombre.strip() and
            isinstance(cultivo, str) and
            cultivo.strip()):

            if isinstance(area, (int, float)):
                if area > 0:
                    self.nombre = nombre
                    self.cultivo = cultivo
                    self.area = float(area)
                else:
                    raise ValueError("El área de la parcela debe ser un número positivo")
            else:
                raise TypeError("El área de la parcela debe ser un número")
        else:
            raise ValueError("Valores inválidos para la parcela")

        self.produccion = []

    def agregar_produccion(self, produccion):
        if isinstance(produccion, (int, float)):
            if produccion >= 0:
                self.produccion.append(produccion)
            else:
                raise ValueError("La producción debe ser un número no negativo")
        else:
            raise TypeError("La producción debe ser un valor numérico")
            
    def calcular_produccion_total(self):
        return sum(self.produccion)

    def calcular_rendimiento(self):
            return self.calcular_produccion_total() / self.area

    def produccion_promedio(self):
        if len(self.produccion) > 0:
            return self.calcular_produccion_total() / len(self.produccion)
        else:
            return None

    def tiene_registros(self):
        return len(self.produccion) > 0

p1 = Parcela("Norte", "Café", 2)
p1.agregar_produccion(400)
p1.agregar_produccion(500)

p2 = Parcela("Sur", "Plátano", 3)
p2.agregar_produccion(600)

finca = Finca("La Esperanza", "Caldas", 15, "Ana")

finca.agregar_parcela(p1)
finca.agregar_parcela(p2)