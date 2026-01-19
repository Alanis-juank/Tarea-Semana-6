# Clase base: Empleado
# Aplica Encapsulación
# --------------------------------------------------
class Empleado:
    def __init__(self, nombre, salario):
        self.nombre = nombre
        self.__salario = salario  # Atributo privado (Encapsulación)

    # Getter para obtener el salario
    def get_salario(self):
        return self.__salario

    # Setter para modificar el salario
    def set_salario(self, nuevo_salario):
        if nuevo_salario > 0:
            self.__salario = nuevo_salario
        else:
            print("Error: El salario debe ser mayor a cero")

    # Método que será sobrescrito (Polimorfismo)
    def calcular_salario(self):
        return self.__salario

    # Método para mostrar información del empleado
    def mostrar_informacion(self):
        print("Empleado:", self.nombre)
        print("Salario:", self.calcular_salario())


# --------------------------------------------------
# Clase derivada: EmpleadoTiempoCompleto
# Aplica Herencia y Polimorfismo
# --------------------------------------------------
class EmpleadoTiempoCompleto(Empleado):
    def __init__(self, nombre, salario, bono):
        super().__init__(nombre, salario)  # Herencia
        self.bono = bono

    # Polimorfismo: sobrescritura del método
    def calcular_salario(self):
        return self.get_salario() + self.bono


# --------------------------------------------------
# Creación de objetos (Instancias)
# --------------------------------------------------
empleado_base = Empleado("Christopher", 600)
empleado_completo = EmpleadoTiempoCompleto("Christopher", 600, 150)

# --------------------------------------------------
# Uso de métodos
# --------------------------------------------------
print("=== Empleado Base ===")
empleado_base.mostrar_informacion()

print("\n=== Empleado Tiempo Completo ===")
empleado_completo.mostrar_informacion()
