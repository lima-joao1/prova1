class Oportunidade():
    def __init__(self, cliente, campanha):
        self.__cliente = cliente
        self.__campanha = campanha

    def to_dict(self):
        return {
        "cliente": self.__cliente.to_dict(),
        "campanha": self.__campanha.to_dict()
    }

    @classmethod
    def from_dict(cls, data):
        from Cliente import Cliente
        from Campanha import Campanha
        cliente = Cliente.from_dict(data["cliente"])
        campanha = Campanha.from_dict(data["campanha"])
        return cls(cliente, campanha)

    def getCliente(self):
        return self.__cliente

    def getCampanha(self):
        return self.__campanha

    def __str__(self):
        return f"Cliente:\n{self.__cliente} \n\nCampanha:\n{self.__campanha}"