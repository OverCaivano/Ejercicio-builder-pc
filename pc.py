class PC:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.gpu = None

    def mostrar_configuracion(self):
        print("Configuración de la PC:")
        if self.cpu:
            self.cpu.mostrar()
        if self.ram:
            self.ram.mostrar()
        if self.gpu:
            self.gpu.mostrar()