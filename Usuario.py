class Usuario:
    def __init__(self, nome, email, tipo ,senha):
        self.__nome = nome
        self.__email = email
        self.__tipo = tipo
        self.__senha = senha

    def getNome(self):
        return self.__nome
    
    def getEmail(self):
        return self.__email
    
    def getTipo(self):
        return self.__tipo
    
    def getSenha(self):
        return self.__senha

    def to_dict(self):
        return {
            "nome": self.__nome,
            "email": self.__email,
            "tipo": self.__tipo,
            "senha": self.__senha
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["nome"], data["email"], data["tipo"], data["senha"])

    def __str__(self):
        if (self.__tipo == "Gerente"):
            return f"Nome do usuário: \033[32m{self.__nome}\033[0m \nE-mail do usuário: \033[30m{self.__email}\033[0m \nTipo do usuário: \033[31m{self.__tipo}\033[0m"
        elif (self.__tipo == "Vendedor"):
            return f"Nome do usuário: \033[32m{self.__nome}\033[0m \nE-mail do usuário: \033[30m{self.__email}\033[0m \nTipo do usuário: \033[34m{self.__tipo}\033[0m"
            