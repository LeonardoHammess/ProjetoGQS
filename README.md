# Cadastro de Pessoas

Projeto acadêmico da disciplina de **Gestão da Qualidade de Software (GQS)**. A aplicação de
console permite gerenciar cadastros de pessoas e demonstra práticas de orientação a objetos,
separação de responsabilidades, testes automatizados, análise estática e persistência.

## Funcionalidades

- Cadastrar pessoas com nome, idade e e-mail.
- Consultar, alterar e listar cadastros.
- Analisar faixa etária, situação e provedor do e-mail e condição de contato.
- Persistir registros em memória ou em uma tabela MySQL, por meio de implementações distintas
  do mesmo contrato de repositório.

## Tecnologias e requisitos

- Python 3.10 ou superior e `pip`.
- MySQL Connector/Python para a persistência MySQL.
- Docker com o plugin Docker Compose v2 para iniciar os serviços MySQL declarados em
  `infra/compose.yaml`.
- Pytest, Pylint e pre-commit, instalados por `requirements.txt`.
- RADON para análise de complexidade; não está listado em `requirements.txt` e deve ser
  instalado separadamente.
- Google Chrome para executar os scripts Selenium opcionais em `selenium_tests/`.

## Estrutura do repositório

```text
ProjetoGQS/
├── docs/
│   └── checklist.md
├── infra/
│   └── compose.yaml
├── selenium_tests/
│   ├── login_utils.py
│   ├── selenium_login_invalido.py
│   └── selenium_login_valido.py
├── src/
│   ├── cadastro.py
│   ├── main.py
│   ├── pessoa.py
│   ├── repositorio_pessoas.py
│   ├── repositorio_pessoas_memoria.py
│   └── repositorio_pessoas_mysql.py
├── tests/
│   ├── test_cadastro.py
│   ├── test_pessoa.py
│   └── test_repositorio_mysql.py
├── .gitignore
├── .pre-commit-config.yaml
├── .pylintrc
├── CONTRIBUTING.md
├── pytest.ini
├── README.md
└── requirements.txt
```

O repositório também contém arquivos `.pyc` preexistentes e versionados em `src/__pycache__/`.
São artefatos gerados, não código-fonte; permanecem preservados e não são removidos por esta
revisão. O `.gitignore` impede que novos arquivos desse tipo sejam adicionados sem afetar os já
versionados.

## Arquitetura e persistência

- `Pessoa` representa os dados de uma pessoa.
- `CadastroPessoas` coordena as operações e delega o armazenamento ao repositório recebido.
- `RepositorioPessoas` é o contrato abstrato comum: cadastrar, buscar, listar e alterar.
- `RepositorioPessoasMemoria` implementa o contrato usando uma lista; os dados duram somente
  enquanto o processo estiver em execução.
- `RepositorioPessoasMySQL` implementa o mesmo contrato para a tabela `pessoa` no MySQL. Usa
  consultas parametrizadas e abre conexões para executar as operações.

O ponto de entrada `src/main.py` define atualmente `USAR_MYSQL = True` e seleciona o repositório
por essa constante: a execução padrão usa MySQL, sem opção de seleção no menu nem variável de
ambiente para trocar o tipo de persistência. A implementação em memória continua disponível e é
usada por `CadastroPessoas` quando nenhum repositório é fornecido.

## Ambiente Python

Execute na raiz do repositório, em Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pre_commit install
```

Se a política de execução do PowerShell impedir a ativação, consulte a política configurada no
ambiente antes de alterá-la. Os testes unitários não precisam do Docker nem de um servidor MySQL.

## MySQL e Docker Compose

O arquivo `infra/compose.yaml` declara dois serviços MySQL 8.4.13:

- `principal`, publicado em `127.0.0.1:3307`.
- `replica`, publicado em `127.0.0.1:3308`.

Cada serviço usa seu próprio volume nomeado (`principal-data` e `replica-data`). O Compose
fornece parâmetros de servidor compatíveis com replicação GTID, mas **iniciar os contêineres
não configura automaticamente a replicação em uma instalação nova**. A relação entre os
servidores deve ser configurada seguindo o procedimento do laboratório antes de considerar a
réplica operacional.

Inicie e verifique os serviços a partir da raiz:

```powershell
docker compose -f .\infra\compose.yaml up -d
docker compose -f .\infra\compose.yaml ps
docker compose -f .\infra\compose.yaml exec principal mysql -uroot -p
```

O comando do cliente MySQL solicita a senha no terminal. O Compose contém uma credencial fixa de
laboratório para o usuário root; ela não é reproduzida nesta documentação. Não reutilize essa
configuração em produção nem publique credenciais reais. Os volumes persistem os dados entre
reinicializações; não use `down -v` se quiser preservá-los.

O Compose não cria o banco nem a tabela que a aplicação espera. Conectado ao serviço `principal`,
prepare o esquema compatível com as consultas do repositório:

```sql
CREATE DATABASE IF NOT EXISTS cadastro;
USE cadastro;
CREATE TABLE IF NOT EXISTS pessoa (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    idade INT NOT NULL,
    email VARCHAR(200) NOT NULL UNIQUE
);
```

Para encerrar os serviços sem remover os volumes:

```powershell
docker compose -f .\infra\compose.yaml down
```

### Variáveis de ambiente do MySQL

`RepositorioPessoasMySQL.aPartirDoAmbiente()` lê as variáveis abaixo. `DB_PORT`, `DB_USER` e
`DB_PASSWORD` são necessárias; `DB_HOST` assume `localhost` e `DB_NAME` assume `cadastro` quando
não definidas.

| Variável | Uso |
| --- | --- |
| `DB_HOST` | Host do servidor MySQL |
| `DB_PORT` | Porta do servidor |
| `DB_USER` | Usuário do banco |
| `DB_PASSWORD` | Senha do usuário |
| `DB_NAME` | Banco da aplicação |

Para uma execução local contra o serviço principal, configure-as na sessão atual do PowerShell.
Substitua os marcadores por valores locais; não grave senhas reais no histórico, no repositório
ou em arquivos versionados:

```powershell
$env:DB_HOST = "127.0.0.1"
$env:DB_PORT = "3307"
$env:DB_USER = "<usuario-local>"
$env:DB_PASSWORD = "<senha-local>"
$env:DB_NAME = "cadastro"
```

O serviço `replica` está disponível na porta `3308`, mas a aplicação não distribui leituras e
escritas entre os dois servidores. Só aponte a aplicação para a réplica se a replicação tiver
sido configurada e se essa utilização for intencional.

## Executar o sistema

Com o MySQL, o esquema e as variáveis configurados, execute na raiz:

```powershell
python .\src\main.py
```

O menu oferece cadastro, consulta, alteração, listagem, análise e saída. No estado atual, a
aplicação seleciona o MySQL por padrão. O backend em memória não é selecionável pela interface;
a constante `USAR_MYSQL` em `src/main.py` determina qual repositório o ponto de entrada cria.

## Testes e ferramentas de qualidade

Execute os testes automatizados na raiz:

```powershell
python -B -m pytest -v
```

Os testes MySQL em `tests/test_repositorio_mysql.py` são ignorados quando `TESTE_DB_NAME` não está
definida. Para executá-los, configure também `TESTE_DB_HOST`, `TESTE_DB_PORT`, `TESTE_DB_USER` e
`TESTE_DB_PASSWORD`, e use um banco de testes isolado cujo nome não seja `cadastro`. Esses testes
precisam de uma tabela `pessoa` compatível e gravam dados; não os aponte para produção.

Verificações de qualidade:

```powershell
python -m pylint --rcfile=.pylintrc src
python -m radon cc src -s -a
python -m pre_commit run --all-files
```

- **Pylint** analisa `src/` conforme `.pylintrc`.
- **RADON** calcula a complexidade ciclomática; instale-o separadamente no ambiente com
  `python -m pip install radon`.
- **pre-commit** executa os hooks locais configurados: Pylint nos arquivos Python e Pytest.
  `python -m pre_commit install` configura a execução dos hooks antes de commits.
- **Selenium** tem scripts manuais de teste de login, independentes da suíte Pytest:
  `python .\selenium_tests\selenium_login_valido.py` e
  `python .\selenium_tests\selenium_login_invalido.py`. Requer Google Chrome e acesso ao site
  externo usado por esses testes.

O desenvolvimento incorpora separação de responsabilidades, um contrato comum para persistência,
testes automatizados, análise estática e verificações pré-commit. Consulte
[CONTRIBUTING.md](CONTRIBUTING.md) para o fluxo de contribuição e [docs/checklist.md](docs/checklist.md)
para o checklist de inspeção.
