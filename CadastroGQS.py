"""Sistema de cadastro, consulta, alteração e análise de pessoas."""

# Sistema de Cadastro de Pessoas - versao 2
# novos requisitos: menu, consulta, alteracao e listagem

def exibir_menu():
    """Exibe o menu e retorna a opção selecionada."""
    print("=========================")
    print(" CADASTRO DE PESSOAS")
    print("=========================")
    print("1 - Cadastrar pessoa")
    print("2 - Consultar pessoa")
    print("3 - Alterar pessoa")
    print("4 - Listar pessoas")
    print("5 - Analisar pessoa")
    print("6 - Sair")
    return int(input("Escolha uma opcao: "))

def cadastrar_pessoa(nomes, idades, emails):
    """Solicita os dados de uma pessoa e os adiciona às listas paralelas."""
    nome = input("Informe o nome: ")
    nomes.append(nome)
    idade = int(input("Informe a idade: "))
    idades.append(idade)
    email = input("Informe o email: ")
    emails.append(email)
    if idade >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")

def exibir_pessoa(nomes, idades, emails, pos):
    """Exibe os dados e a situação etária da pessoa na posição informada."""
    print("Nome: " + nomes[pos])
    print("Idade: " + str(idades[pos]))
    print("E-mail: " + emails[pos])
    if int(idades[pos]) >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")

def buscar_pessoa(nomes, nome_procurado):
    """Retorna a posição do nome procurado ou -1 se não estiver cadastrado."""
    pos = 0
    while pos < len(nomes):
        if nomes[pos] == nome_procurado:
            return pos
        pos = pos + 1
    return -1

def consultar_pessoa(nomes, idades, emails):
    """Solicita um nome e exibe seus dados quando encontrado."""
    procurado = input("Nome para consultar: ")
    pos = buscar_pessoa(nomes, procurado)
    if pos == -1:
        print("Nao encontrado")
    else:
        exibir_pessoa(nomes, idades, emails, pos)

def alterar_pessoa(nomes, idades, emails):
    """Localiza uma pessoa e atualiza seus dados nas listas paralelas."""
    procurado = input("Nome para alterar: ")
    pos = buscar_pessoa(nomes, procurado)
    if pos == -1:
        print("Nao encontrado")
    else:
        nomes[pos] = input("Novo nome: ")
        idades[pos] = int(input("Nova idade: "))
        emails[pos] = input("Novo e-mail: ")
        print("Pessoa alterada!")
        exibir_pessoa(nomes, idades, emails, pos)

def listar_pessoas(nomes, idades, emails):
    """Exibe as pessoas cadastradas e o total de registros."""
    if len(nomes) == 0:
        print("Nenhuma pessoa cadastrada")
    pos = 0
    while pos < len(nomes):
        exibir_pessoa(nomes, idades, emails, pos)
        print("-------------------------")
        pos = pos + 1
    print("Total: " + str(len(nomes)))

def classificar_faixa_etaria(idade):
    """Retorna a faixa etária correspondente à idade informada."""
    if idade < 12:
        return "Crianca"
    if idade < 18:
        return "Adolescente"
    if idade < 30:
        return "Adulto jovem"
    if idade < 60:
        return "Adulto"
    return "Idoso"

def avaliar_email(email):
    """Classifica o e-mail como ausente, inválido ou utilizável."""
    if email == "":
        return "ausente"
    if "@" not in email:
        return "invalido"
    return "utilizavel"

def identificar_provedor(email):
    """Retorna o provedor reconhecido pelo domínio do e-mail."""
    if email.endswith("@gmail.com"):
        return "Gmail"
    if email.endswith("@outlook.com"):
        return "Outlook"
    if email.endswith("@hotmail.com"):
        return "Hotmail"
    if email.endswith("@utfpr.edu.br"):
        return "UTFPR"
    return "Outro"

def definir_condicao_contato(idade, email):
    """Retorna a condição de contato a partir da idade e do e-mail."""
    if idade >= 18 and email != "":
        return "Cadastro apto para contato"
    if idade >= 18 and email == "":
        return "Maior de idade sem contato"
    if idade < 18 and email != "":
        return "Menor de idade com contato"
    return "Menor de idade sem contato"

def analisar_pessoa(nomes, idades, emails):
    """Exibe a análise etária, do e-mail e da condição de contato."""
    procurado = input("Nome para analisar: ")
    pos = buscar_pessoa(nomes, procurado)

    if pos == -1:
        print("Pessoa nao encontrada")
        return

    idade = idades[pos]
    email = emails[pos]

    print("Faixa etaria: " + classificar_faixa_etaria(idade))

    situacao_email = avaliar_email(email)

    if situacao_email == "ausente":
        print("Cadastro incompleto: sem e-mail")
    elif situacao_email == "invalido":
        print("E-mail invalido")
    else:
        print("Provedor: " + identificar_provedor(email))

    print(definir_condicao_contato(idade, email))

def main():
    """Executa o fluxo principal do cadastro de pessoas."""
    nomes = []
    idades = []
    emails = []
    op = 0

    while op != 6:
        op = exibir_menu()

        match op:
            case 1:
                cadastrar_pessoa(nomes, idades, emails)
            case 2:
                consultar_pessoa(nomes, idades, emails)
            case 3:
                alterar_pessoa(nomes, idades, emails)
            case 4:
                listar_pessoas(nomes, idades, emails)
            case 5:
                analisar_pessoa(nomes, idades, emails)
            case 6:
                print("Saindo...")
            case _:
                print("Opcao invalida")

    print("Fim do programa")


if __name__ == "__main__":
    main()
