from ArquivoUsuario import ArquivoUsuario
from OportunidadeCompleta import OportunidadeCompleta
from Usuario import Usuario
from Vendedor import Vendedor
from Gerente import Gerente
from Cliente import Cliente
from Campanha import Campanha
from Oportunidade import Oportunidade
from OportunidadesAprovadas import OportunidadesAprovadas

def showActions(usuario):
    if (usuario.getTipo() == "Vendedor"): # vendedor
        
        for vend in arquivoUsuarios.getVendedores():
            if (vend.getNome() == usuario.getNome()):
                vendedor = vend
                break

        print(f"Seja bem vindo(a), \n\n{vendedor}.")
        while True:        
            print("\nO que você deseja fazer?\n")
            print("""1 - Cadastrar cliente
2 - Criar oportunidade de venda
3 - Mostrar seus clientes
0 - Sair""")

            choice = int(input("\nSelecione uma opção [0-3]: "))

            if (choice == 1): # cadastra cliente
                clienteNome = input("Digite o nome do cliente: ")
                clienteEmail = input("Digite o email do cliente: ")
                clienteTelefone = input("Digite o telefone do cliente: ")
                clienteCidade = input("Digite a cidade do cliente: ")
                clientePotencial = int(input("Digite o valor potencial do cliente: R$ "))
                clienteStatus = input("Digite o status do cliente: ")
                cliente = Cliente(clienteNome, clienteEmail, clienteTelefone, clienteCidade, clientePotencial, clienteStatus)
                vendedor.addCliente(cliente)
                print(f"\nVendedor \033[34m{vendedor.getNome()}\033[0m cadastrou o cliente: \n")
                print(cliente)
            
            elif (choice == 2): # criar oportunidade; seleciona cliente e uma campanha já registrada
                print("\nSeus clientes disponíveis: \n")
                i = 1
                print("=======================================")

                for cliente in vendedor.getClientes():

                    print(f"{i} - {cliente}")
                    i += 1
                    print("=======================================")
                    print()

                indiceCliente = int(input(f"\nSelecione um cliente [1 - {len(vendedor.getClientes())}]: "))
                cliente = vendedor.getCliente(indiceCliente)
                print(f"\nCliente selecionado: \n{cliente}\n")


                print("\nSelecione um gerente responsável para a oportunidade: \n")
                print("=======================================")
                
                j = 1

                for gerente in arquivoUsuarios.getGerentes():
                    print(f"{j} - {gerente}")
                    j += 1
                    print("=======================================")
                    print()
                
                gerenteIndice = int(input(f"\nSelecione um gerente [1 - {len(arquivoUsuarios.getGerentes())}]: "))
                gerente = arquivoUsuarios.getGerente(gerenteIndice)

                print("\nCampanhas disponibilizadas pelo gerente selecionado: \n")
                
                if (not gerente.getCampanhas()):
                    print("Nenhuma campanha disponibilizada pelo gerente selecionado.")

                else:
                    print("=======================================")
                    i = 1

                    for campanha in gerente.getCampanhas():
                        print(f"{i} - {campanha}")
                        i  += 1
                        print("=======================================")
                        print()


                    campanhaIndice = int(input(f"\nSelecione uma campanha [1 - {len(gerente.getCampanhas())}]: "))
                    campanha = gerente.getCampanha(campanhaIndice)

                    oportunidade = Oportunidade(cliente, campanha)

                    gerente.addOportunidade(oportunidade)

            elif (choice == 3):
                print("""1 - Cidade
2 - Faixa de valor potencial""")
                
                parametro = int(input("\nSelecione o parâmetro de filtragem [1-2]: "))

                if (parametro == 1):
                    cidade = input("Digite a cidade: ")

                    for cliente in vendedor.getClientes():
                        if (cliente.getCidade() == cidade):
                            print()
                            print(cliente)
                            print()
                elif (parametro == 2):
                    valorMinimo = float(input("Digite o valor mínimo da oportunidade: R$ "))
                    
                    for cliente in vendedor.getClientes():
                        if (cliente.getPotencial() >= valorMinimo):
                            print()
                            print(cliente)
                            print()

            elif (choice == 0):
                break
            
            else:
                print("Opção inválida.")

    elif (usuario.getTipo() == "Gerente"):

        for ger in arquivoUsuarios.getGerentes():
            if (ger.getNome() == usuario.getNome()):
                gerente = ger
                break
        
        print(f"Seja bem-vindo(a), \n\n{gerente}.")
        while True:
            print("\nO que você deseja fazer?\n")
            print("""1 - Cadastrar campanha
2 - Mostrar oportunidades registradas
3 - Mostrar oportunidades finalizadas (histórico)
0 - Sair""")
            
            choice = int(input("\nSelecione uma opção [0 - 2]: "))

            if (choice == 1): # cadastrando campanha
                campanhaNome = input("Escreva o nome da campanha: ")
                campanhaDescricao = input("Descreva a campanha: ")
                dataInicioCampanha = input("Data de início da campanha (dd/mm/yyyy): ")
                dataFimCampanha = input("Data de fim da campanha (dd/mm/yyyy): ")
                orcamentoCampanha = float(input("Orçamento da campanha: R$ "))

                campanha = Campanha(campanhaNome, campanhaDescricao, dataInicioCampanha, dataFimCampanha, orcamentoCampanha)
                gerente.addCampanha(campanha)

            elif (choice == 2): # mostra todas as oportunidades em aberto
                i = 1

                if (not gerente.getOportunidades()):
                    print("Nenhuma oportunidade cadastrada.")
                else:
                    print("=======================================")    
                    for oportunidade in gerente.getOportunidades():

                        print(f"{i} - {oportunidade}")
                        i += 1
                        print("=======================================")


                    oportunidadeIndice = int(input(f"\nSelecione uma oportunidade [1 - {len(gerente.getOportunidades())}]: "))
                    oportunidade = gerente.getOportunidade(oportunidadeIndice)

                    print(f"\nOportunidade selecionada: \n\n{oportunidade}\n")

                    approval = input("Aprovar ou recusar a oportunidade? (A/R): ").capitalize()
                    
                    while (approval != "A" and approval != "R"):
                        print("Entrada inválida.")
                        approval = input("Aprovar ou recusar a oportunidade? (A/R): ").capitalize()

                    if (approval == "A"):
                        print("Oportunidade aprovada. Pronta para ser executada.")
                        notaOportunidade = int(input("Digite uma nota para a oportunidade [0-10]: "))
                        comentarioOportunidade = input("Escreva um comentário para a oportunidade: ")
                        oportunidadeCompleta = OportunidadeCompleta(oportunidade.getCliente(), oportunidade.getCampanha(), notaOportunidade, comentarioOportunidade)
                        aprovadas.addOportunidade(oportunidadeCompleta)
                    
                    else:
                        print("Oportunidade recusada.")
                        gerente.removeOportunidade(oportunidade)
                    
            elif (choice == 3):
                print("=====================")
                print("""1 - Valor mínimo
2 - Cidade""")


                choice = int(input("Digite o tipo de parâmetro para filtragem [1-2]: "))
                if (choice == 1):
                    valor = float(input("Digite o valor mínimo: "))
                    for oportunidade in aprovadas.getAprovadas():
                        print("=====================")
                        if (oportunidade.getCliente().getPotencial() >= valor):
                            print()
                            print(oportunidade)
                            print("=====================")
                            print()

                elif (choice == 2):
                    cidade = input("Digite a cidade: ")
                    for oportunidade in aprovadas.getAprovadas():
                        print("=====================")
                        if (oportunidade.getCliente().getCidade() == cidade):
                            print()
                            print(oportunidade)
                            print()
                            print("=====================")

            
            elif (choice == 0):
                break
                

def login():

    while True:
        nomeUsuario = input("Digite o nome de usuário: ")
        if (nomeUsuario not in arquivoUsuarios.getUsuariosNomes()):
            print("Usuário não cadastrado.")
        else:
            break

    usuario = arquivoUsuarios.getUsuarioPorNome(nomeUsuario)
    
    senhaUsuario = input("Digite sua senha: ")
    
    if (usuario.getSenha() == senhaUsuario):
        print("\033[42m\nLogin realizado com sucesso.\033[0m")
        print()
        showActions(usuario)

    else:
        print("Senha inválida.")

def commandManager(command):
    if (command == 1):
        userRegister()
    elif (command == 2):
        login()

def userRegister(): # função p/ cadastrar usuários
    while True:
        nomeEmUso = False

        nomeUsuario = input("\nDigite seu nome de usuário: ")
        for usuario in arquivoUsuarios.getUsuarios(): # checamos se o usuário já está em uso
            if (usuario.getNome() == nomeUsuario):
                print("Nome de usuário já está em uso. Tente novamente.")
                nomeEmUso = True
                break
        
        if (not nomeEmUso):
            break

    emailUsuario = input("\nDigite seu e-mail: ")

    while True:
        print()
        print("\033[30mTipos de usuário disponíveis:\033[0m")
        print("""1 - Vendedor 
2 - Gerente""")

        tipoOpcao = int(input("\nSelecione o tipo de usuário [1-2]: "))
        if (tipoOpcao == 1):
            tipoUsuario = "Vendedor"
            break
        elif (tipoOpcao == 2):
            tipoUsuario = "Gerente"
            break
        else:
            print("Valor inválido. Tente novamente.")

    senhaUsuario = input("\nDigite sua senha: ")

    while nomeUsuario in senhaUsuario: # checamos se o nome de usuário digitado está contido dentro da senha
        print("Senha não pode conter o nome de usuário. Tente novamente.")
        senhaUsuario = input("\nDigite sua senha: ")

    if (tipoUsuario == "Vendedor"):
        usuario = Vendedor(nomeUsuario, emailUsuario, tipoUsuario, senhaUsuario)
        arquivoUsuarios.addVendedor(usuario)
    
    elif (tipoUsuario == "Gerente"):
        usuario = Gerente(nomeUsuario, emailUsuario, tipoUsuario, senhaUsuario)
        arquivoUsuarios.addGerente(usuario)


    arquivoUsuarios.add(usuario)
    
    print()
    print("==================================================")
    print(usuario) # usamos método __str__ definido na classe Usuario
    print("Cadastro efetivado!")
    print("==================================================")

    print()


arquivoUsuarios = ArquivoUsuario()
aprovadas = OportunidadesAprovadas()

while True:
    print("\n********************** Customer Relationship Manager **********************")
    print("1 - Cadastrar usuário")
    print("2 - Logar no servidor")
    print("0 - Fechar programa")


    command = int(input("\nSelecione uma funcionalidade [0 - 2]: "))
    
    if (command == 0):
        arquivoUsuarios.salvar()   
        aprovadas.salvar()         
        break

    commandManager(command)