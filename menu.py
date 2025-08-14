from pc_builder import PCBuilder
from tienda import Tienda

class Menu:
    def mostrar(self):
        tienda = Tienda.get_instancia()
        while True:
            print("\n--- Menú PC ---")
            print("1. Construir una nueva PC")
            print("2. Ver PCs construidas")
            print("0. Salir")

            opcion = input("Seleccione una opción: ")

            if opcion == "1":
                builder = PCBuilder()
                cpu = input("Ingrese la CPU: ")
                builder.agregar_cpu(cpu)
                ram = input("Ingrese la RAM: ")
                builder.agregar_ram(ram)
                gpu = input("Ingrese la GPU: ")
                builder.agregar_gpu(gpu)
                pc = builder.obtener_pc()
                tienda.agregar_pc(pc)
                print("Su PC ya ha sido construida y agregada a la tienda.")

            elif opcion == "2":
                tienda.listar_pcs()

            elif opcion == "0":
                print("Hasta la proxima.")
                break

            else:
                print("Opción no valida.")