from pc import PC
from cpu import CPU
from ram import RAM
from gpu import GPU

class PCBuilder:
    def __init__(self):
        self.pc = PC()

    def agregar_cpu(self, nombre):
        self.pc.cpu = CPU(nombre)

    def agregar_ram(self, nombre):
        self.pc.ram = RAM(nombre)

    def agregar_gpu(self, nombre):
        self.pc.gpu = GPU(nombre)

    def obtener_pc(self):
        return self.pc