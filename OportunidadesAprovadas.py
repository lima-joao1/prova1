import json
import os
from Oportunidade import Oportunidade

class OportunidadesAprovadas:
    ARQUIVO = "oportunidades_aprovadas.json"

    def __init__(self):
        self.__aprovadas = []
        self.__carregar()


    def getAprovadas(self):
        return self.__aprovadas

    def addOportunidade(self, oportunidade):
        self.__aprovadas.append(oportunidade)

    def salvar(self):
        data = [o.to_dict() for o in self.__aprovadas]
        with open(self.ARQUIVO, "w") as f:
            json.dump(data, f, indent=4)

    def __carregar(self):
        if not os.path.exists(self.ARQUIVO):
            return
        with open(self.ARQUIVO, "r") as f:
            data = json.load(f)
        for o in data:
            self.__aprovadas.append(Oportunidade.from_dict(o))