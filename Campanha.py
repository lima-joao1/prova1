class Campanha():
    def __init__(self, titulo, descricao, inicio, fim, orcamento):
        self.__titulo = titulo
        self.__descricao = descricao
        self.__inicio = inicio
        self.__fim = fim
        self.__orcamento = orcamento

    def to_dict(self):
        return {
        "titulo": self.__titulo,
        "descricao": self.__descricao,
        "inicio": self.__inicio,
        "fim": self.__fim,
        "orcamento": self.__orcamento
    }

    @classmethod
    def from_dict(cls, data):
        return cls(data["titulo"], data["descricao"], data["inicio"],
                data["fim"], data["orcamento"])

    def __str__(self):
        if (self.__orcamento >= 10000):
            return f"\033[30mTítulo:\033[0m {self.__titulo} \n\033[30mDescrição:\033[0m {self.__descricao} \n\033[30mData de Início:\033[0m {self.__inicio} \n\033[30mData de fim:\033[0m {self.__fim} \n\033[30mOrçamento da campanha:\033[31m R${self.__orcamento:.2f}\033[0m"
        else:
            return f"\033[30mTítulo:\033[0m {self.__titulo} \n\033[30mDescrição:\033[0m {self.__descricao} \n\033[30mData de Início:\033[0m {self.__inicio} \n\033[30mData de fim:\033[0m {self.__fim} \n\033[30mOrçamento da campanha:\033[0m R${self.__orcamento:.2f}"
