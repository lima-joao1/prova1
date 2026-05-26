from Usuario import Usuario

class Vendedor(Usuario):
    def __init__(self, nome, email, tipo, senha):
        super().__init__(nome, email, tipo, senha)
        self.__clientes = []

    def addCliente(self, cliente):
        self.__clientes.append(cliente)

    def getClientes(self):
        return self.__clientes
    
    def getCliente(self, index):
        return self.__clientes[index - 1]
    

    def to_dict(self):
        return {
        "nome": self.getNome(),
        "email": self.getEmail(),
        "tipo": self.getTipo(),
        "senha": self.getSenha(),
        "clientes": [c.to_dict() for c in self.__clientes]
    }

    @classmethod
    def from_dict(cls, data):
        from Cliente import Cliente
        v = cls(data["nome"], data["email"], data["tipo"], data["senha"])
        for c in data["clientes"]:
            v.addCliente(Cliente.from_dict(c))
        return v