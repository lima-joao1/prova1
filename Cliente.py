class Cliente():
    def __init__(self, nome, email, telefone, cidade, potencial, status):
        self.__nome = nome
        self.__email = email
        self.__telefone = telefone
        self.__cidade = cidade
        self.__potencial = potencial
        self.__status = status

    def getCidade(self):
        return self.__cidade
    
    def getPotencial(self):
        return self.__potencial

    def to_dict(self):
        return {
        "nome": self.__nome,
        "email": self.__email,
        "telefone": self.__telefone,
        "cidade": self.__cidade,
        "potencial": self.__potencial,
        "status": self.__status
    }

    @classmethod
    def from_dict(cls, data):
        return cls(data["nome"], data["email"], data["telefone"],
                data["cidade"], data["potencial"], data["status"])
    
    def __str__(self):
        return f"\033[30mNome:\033[0m {self.__nome} \n\033[30mEmail:\033[0m {self.__email} \n\033[30mTelefone:\033[0m {self.__telefone} \n\033[30mCidade:\033[0m {self.__cidade} \n\033[30mPotencial: \033[0mR$ {self.__potencial} \n\033[30mStatus:\033[0m {self.__status}"