class Vehiculo:
    def __init__(self, placa: str, marca: str, precio_dia: float):
        self.placa = placa
        self.marca = marca
        self.precio_dia = precio_dia

    @property
    def precio_dia(self):
        return self._precio_dia

    @precio_dia.setter
    def precio_dia(self, precio_dia):
        if isinstance(precio_dia, bool) or not isinstance(precio_dia, (int, float)):
            raise ValueError("Dato invalido")

        if precio_dia <= 0:
            raise ValueError("Precio invalido, debe ser mayor de 0")

        self._precio_dia = precio_dia

class Auto(Vehiculo):
    def __init__(self, placa: str, marca: str, precio_dia: float):
        super().__init__(placa, marca, precio_dia)
    

    def costo(self, dias):
        seguro = 150
        if dias > 3:
            return (self.precio_dia * dias) + seguro
        else:
            return self.precio_dia * dias

    def __str__(self):
        return f"Placa del auto: {self.placa} | Marca: {self.marca} | Precio por dia: {self.precio_dia}"

class Moto(Vehiculo):
    def __init__(self, placa: str, marca: str, precio_dia: float):
        super().__init__(placa, marca, precio_dia)


    def costo(self, dias):
        descuento = 0.10
        if dias >= 5:
            return self.precio_dia * dias - (self.precio_dia * dias * descuento)
        else:
            return self.precio_dia * dias

    def __str__(self):
            return f"Placa de la moto: {self.placa} | Marca: {self.marca} | Precio por dia: {self.precio_dia}"

class Inventario:
    def __init__(self):
        self.inventario = []

    def registrar_vehiculo(self, vehiculo):
        self.inventario.append(vehiculo)

    def lista_de_vehiculo(self):
        for vehiculo in self.inventario:
            print(vehiculo)

def menu():
    print("1. Registrar vehiculo")
    print("2. Ver todos los vehiculos")
    print("3. Cotizar vehiculo")
    print("4. Salir")

def main():
    inventario = Inventario()
    while True:
        menu()
        try:
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Opcion invalida, seleccione un numero")
            continue

        match opcion:
            case 1:
                try:
                    placa = input("Placa del vehiculo: ").strip()
                    marca = input("Marca del vehiculo: ").strip()
                    precio_dia = float(input("Precio por dia: "))
                    tipo = int(input("Seleccione '1' si es auto o '2' si es moto: "))
                    if tipo == 1:
                        vehiculo = Auto(placa, marca, precio_dia)
                        inventario.registrar_vehiculo(vehiculo)

                    elif tipo == 2:
                        vehiculo = Moto(placa, marca, precio_dia)
                        inventario.registrar_vehiculo(vehiculo)

                    else:
                        print("Opcion invalida, debe ser 1 o 2")

                except ValueError as e:
                    print(f"Error: {e}")

            case 2:
                inventario.lista_de_vehiculo()

            case 3:
                print("Cotizar vehiculo")
                while True:

                    try:
                        dias = int(input("Seleccione los dias que tendra el vehiculo: "))

                    except ValueError:
                        print("Dias invalidos")
                        continue

                    if dias <= 0:
                        print("Numero invalido, debe ser mayor de 0")
                    else:
                        break

                                        
                while True:
                    print("1. Para escoger del menu")
                    print("2. Buscar por placa")
                    print("3. Salir")

                    try:
                        opcion = int(input("Seleccione una opcion: "))

                    except ValueError:
                        print("Dato invalido")
                        continue

                    if opcion == 1:
                        if not inventario.inventario:
                            print("No hay vehículos registrados.")
                            continue

                        for i, vehiculo in enumerate(inventario.inventario, start=1):
                            print(f"{i}. {vehiculo}")

                        try:
                            indice = int(input("Seleccione el número del vehículo: ")) - 1
                            if 0 <= indice < len(inventario.inventario):
                                elegido = inventario.inventario[indice]
                                print(f"El precio a pagar: S/ {elegido.costo(dias):.2f}")
                            else:
                                print("Número fuera de rango.")
                        except ValueError:
                            print("Dato inválido.")
                            


                    elif opcion == 2:
                        placa = input("Placa: ")
                        for i in inventario.inventario:
                            if placa == i.placa:
                                print(f"El precio a pagar: {i.costo(dias)}")

                            else:
                                print("Placa no encontrada.")

                    elif opcion == 3:
                        print("Saliendo")
                        break

                
                    else:    
                        print("Opcion invalida")

            case 4:
                print("Saliendo del sistema...")
                break

            case _:
                print("Opcion invalida")


if __name__ == "__main__":
    main()




