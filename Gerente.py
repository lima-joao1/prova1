from Usuario import Usuario

class Gerente(Usuario):
    def __init__(self, nome, email, tipo, senha):
        super().__init__(nome, email, tipo, senha)
        self.__campanhas = []
        self.__oportunidades = []

    def addCampanha(self, campanha):
        self.__campanhas.append(campanha)
    
    def getCampanhas(self):
        return self.__campanhas
    
    def removeOportunidade(self, oportunidade):
        self.__oportunidades.remove(oportunidade)
    
    def getCampanha(self, index):
        return self.__campanhas[index - 1]
    
    def addOportunidade(self, oportunidade):
        self.__oportunidades.append(oportunidade)

    def getOportunidades(self):
        return self.__oportunidades
    
    def getOportunidade(self, index):
        return self.__oportunidades[index - 1]
    
    def to_dict(self):
        return {
        "nome": self.getNome(),
        "email": self.getEmail(),
        "tipo": self.getTipo(),
        "senha": self.getSenha(),
        "campanhas": [c.to_dict() for c in self.__campanhas],
        "oportunidades": [o.to_dict() for o in self.__oportunidades]
    }

    @classmethod
    def from_dict(cls, data):
        from Campanha import Campanha
        from Oportunidade import Oportunidade
        g = cls(data["nome"], data["email"], data["tipo"], data["senha"])
        for c in data["campanhas"]:
            g.addCampanha(Campanha.from_dict(c))
        for o in data["oportunidades"]:
            g.addOportunidade(Oportunidade.from_dict(o))
        return g