"""Sistema de cadastro, consulta, alteração e análise de pessoas."""

from cadastro import CadastroPessoas
from repositorio_pessoas_memoria import RepositorioPessoasMemoria
from repositorio_pessoas_mysql import RepositorioPessoasMySQL

USAR_MYSQL = True

def criar_repositorio():
    if USAR_MYSQL:
        return RepositorioPessoasMySQL.aPartirDoAmbiente()
    return RepositorioPessoasMemoria()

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

def cadastrar_pessoa(cadastro):
    """Solicita os dados de uma pessoa e os adiciona ao cadastro."""
    nome = input("Informe o nome: ")
    idade = int(input("Informe a idade: "))
    email = input("Informe o email: ")
    cadastro.cadastrar(nome, idade, email)
    if idade >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")

def exibir_pessoa(pessoa):
    """Exibe os dados de uma pessoa."""
    print("Nome: " + pessoa.getNome())
    print("Idade: " + str(pessoa.getIdade()))
    print("E-mail: " + pessoa.getEmail())

    if pessoa.getIdade() >= 18:
        print("Situacao: Maior de idade")
    else:
        print("Situacao: Menor de idade")

def consultar_pessoa(cadastro):
    """Solicita um nome e exibe seus dados quando encontrado."""
    procurado = input("Nome para consultar: ")
    pessoa = cadastro.buscarPorNome(procurado)
    if pessoa is None:
        print("Nao encontrado")
    else:
        exibir_pessoa(pessoa)

def alterar_pessoa(cadastro):
    """Altera os dados de uma pessoa."""
    procurado = input("Nome para alterar: ")
    pessoa = cadastro.buscarPorNome(procurado)
    if pessoa is None:
        print("Nao encontrado")
        return
    novo_nome = input("Novo nome: ")
    nova_idade = int(input("Nova idade: "))
    novo_email = input("Novo e-mail: ")
    pessoa_alterada = cadastro.alterar(
        procurado,
        novo_nome,
        nova_idade,
        novo_email
    )
    if pessoa_alterada is None:
        print("Nao foi possivel alterar a pessoa")
    else:
        print("Pessoa alterada!")
        exibir_pessoa(pessoa_alterada)

def listar_pessoas(cadastro):
    """Exibe as pessoas cadastradas e o total de registros."""
    pessoas = cadastro.listar()
    if len(pessoas) == 0:
        print("Nenhuma pessoa cadastrada")
    pos = 0
    while pos < len(pessoas):
        exibir_pessoa(pessoas[pos])
        print("-------------------------")
        pos = pos + 1
    print("Total: " + str(len(pessoas)))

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

def analisar_pessoa(cadastro):
    """Exibe a análise etária, do e-mail e da condição de contato."""
    procurado = input("Nome para analisar: ")
    pessoa = cadastro.buscarPorNome(procurado)

    if pessoa is None:
        print("Pessoa nao encontrada")
        return

    idade = pessoa.getIdade()
    email = pessoa.getEmail()

    print("Faixa etaria: " + classificar_faixa_etaria(idade))

    situacao_email = avaliar_email(email)

    if situacao_email == "ausente":
        print("Cadastro incompleto: sem e-mail")
    elif situacao_email == "invalido":
        print("E-mail invalido")
    else:
        print("Provedor: " + identificar_provedor(email))

    print(definir_condicao_contato(idade, email))

def executar():
    """Executa o menu principal da aplicação."""
    cadastro = CadastroPessoas(criar_repositorio())
    op = 0

    while op != 6:
        op = exibir_menu()

        match op:
            case 1:
                cadastrar_pessoa(cadastro)
            case 2:
                consultar_pessoa(cadastro)
            case 3:
                alterar_pessoa(cadastro)
            case 4:
                listar_pessoas(cadastro)
            case 5:
                analisar_pessoa(cadastro)
            case 6:
                print("Saindo...")
            case _:
                print("Opcao invalida")

    print("Fim do programa")


if __name__ == "__main__":
    executar()
