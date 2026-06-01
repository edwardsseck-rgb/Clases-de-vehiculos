# 1. CLASE (El molde)
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo
        # 4. ENCAPSULAMIENTO (Atributo privado con __)
        self.__encendido = False 

    # 3. METODOS (Acciones)
    def arrancar(self):
        self.__encendido = True
        return f"El {self.marca} ha arrancado."

    def descripcion(self):
        return f"Vehículo: {self.marca} {self.modelo}"

# 2. HERENCIA (Coche hereda de Vehiculo)
class Coche(Vehiculo):
    def __init__(self, marca, modelo, puertas):
        super().__init__(marca, modelo)
        self.puertas = puertas

    # 6. POLIMORFISMO (Reescribimos el método para que actúe distinto)
    def descripcion(self):
        return f"Coche: {self.marca} {self.modelo} con {self.puertas} puertas."

class Moto(Vehiculo):
    def descripcion(self):
        return f"Moto: {self.marca} {self.modelo} (Solo 2 ruedas)."

# --- EJECUCIÓN ---

# 5. OBJETOS (Instancias de las clases)
mi_coche = Coche("Toyota", "Corolla", 4)
mi_moto = Moto("Yamaha", "MT-07")

# Demostración de Polimorfismo en una lista
inventario = [mi_coche, mi_moto]

for v in inventario:
    print(v.descripcion()) # Cada objeto responde según su propia clase

# Demostración de Encapsulamiento
print(mi_coche.arrancar())
# print(mi_coche.__encendido) # Esto daría ERROR porque es privado