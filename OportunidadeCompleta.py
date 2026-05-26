from Oportunidade import Oportunidade

class OportunidadeCompleta(Oportunidade):
    def __init__(self, cliente, campanha, nota, comentario):
        super().__init__(cliente, campanha)  
        self.__nota = nota
        self.__comentario = comentario

    def getNota(self):
        return self.__nota

    def getComentario(self):
        return self.__comentario

    def to_dict(self):
        d = super().to_dict()        
        d["nota"] = self.__nota
        d["comentario"] = self.__comentario
        return d

    @classmethod
    def from_dict(cls, data):
        from Cliente import Cliente
        from Campanha import Campanha
        cliente = Cliente.from_dict(data["cliente"])
        campanha = Campanha.from_dict(data["campanha"])
        return cls(cliente, campanha, data["nota"], data["comentario"])

    def __str__(self):
        return f"{super().__str__()} \n\nNota: {self.__nota} \nComentário: {self.__comentario}"