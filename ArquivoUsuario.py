import json
import os
from Usuario import Usuario
from Vendedor import Vendedor
from Gerente import Gerente

class ArquivoUsuario:
    ARQUIVO = "arquivo_usuarios.json"
    
    def __init__(self):
        self.__usuarios = []
        self.__vendedores = []
        self.__gerentes = []
        self.__carregar()

    def add(self, usuario):
        self.__usuarios.append(usuario)

    def addVendedor(self, vendedor):
        self.__vendedores.append(vendedor)

    def addGerente(self, gerente):
        self.__gerentes.append(gerente)

    def getVendedores(self):
        return self.__vendedores
    
    def getGerentes(self):
        return self.__gerentes

    def getGerente(self, index):
        return self.__gerentes[index - 1]
    def getUsuarios(self):
        return self.__usuarios
    
    def getUsuarioPorNome(self, nome):
        for usuario in self.__usuarios:
            if (nome == usuario.getNome()):
                return usuario

    def getUsuariosNomes(self):
        nomes = []
        for usuario in self.__usuarios:
            nomes.append(usuario.getNome())
        return nomes
    

    def salvar(self):
        data = {
            "vendedores": [v.to_dict() for v in self.__vendedores],
            "gerentes": [g.to_dict() for g in self.__gerentes]
        }
        with open(self.ARQUIVO, "w") as f:
            json.dump(data, f, indent=4)

    def __carregar(self):
        if not os.path.exists(self.ARQUIVO):
            return
        with open(self.ARQUIVO, "r") as f:
            data = json.load(f)

        for v in data["vendedores"]:
            vendedor = Vendedor.from_dict(v)
            self.__vendedores.append(vendedor)
            self.__usuarios.append(vendedor)  

        for g in data["gerentes"]:
            gerente = Gerente.from_dict(g)
            self.__gerentes.append(gerente)
            self.__usuarios.append(gerente)  