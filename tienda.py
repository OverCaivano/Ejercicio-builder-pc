class Tienda:
    __instancia = None

    def __init__(self):
        if Tienda.__instancia is not None:
            raise Exception("Esta clase es singleton. Usa get_instancia().")
        else:
            self.pcs = []
            Tienda.__instancia = self

    @staticmethod
    def get_instancia():
        if Tienda.__instancia is None:
            Tienda()
        return Tienda.__instancia

    def agregar_pc(self, pc):
        self.pcs.append(pc)

    def listar_pcs(self):
        if not self.pcs:
            print("No hay ninguna PC construida.")
        for i in range(len(self.pcs)):
            print(f"PC #{i + 1}:")
            self.pcs[i].mostrar_configuracion()