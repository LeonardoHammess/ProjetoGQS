# Cadastro de Pessoas

## Objetivo e organização dos arquivos

Projeto acadêmico da disciplina de Gestão da Qualidade de Software, desenvolvido para exercitar
refatoração incremental, orientação a objetos, testes automatizados, análise estática e verificações
automatizadas antes dos commits.

A aplicação de console permite cadastrar, consultar, alterar, listar e analisar pessoas. A análise
apresenta a faixa etária e informações sobre o e-mail e a condição de contato. Atualmente, os dados
ficam em memória e não são preservados entre execuções.

Estrutura atual do repositório:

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
│   └── repositorio_pessoas_memoria.py
├── tests/
│   ├── test_cadastro.py
│   └── test_pessoa.py
├── .gitignore
├── .pre-commit-config.yaml
├── .pylintrc
├── CONTRIBUTING.md
├── pytest.ini
├── requirements.txt
└── README.md
```

Responsabilidades principais:

- `Pessoa` representa uma pessoa e disponibiliza operações para consultar e alterar seus dados.
- `CadastroPessoas` coordena as operações de cadastro e consulta usando um repositório.
- `RepositorioPessoas` define o contrato abstrato de armazenamento.
- `RepositorioPessoasMemoria` implementa esse contrato armazenando os registros em uma lista em
  memória.

O checklist de inspeção está em [docs/checklist.md](docs/checklist.md).

## Requisitos e ambiente Python

É necessário ter Python e pip instalados. Os pacotes da aplicação, testes e hooks estão declarados
em `requirements.txt`. No Windows PowerShell, execute na raiz do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pre_commit install
```

O comando de ativação acima é para PowerShell. Para executar os scripts Selenium, também é
necessário ter o Google Chrome instalado.

## Docker, contêineres e replicação

A infraestrutura em `infra/compose.yaml` declara o projeto Docker Compose
`projetogqs-aula11`, com dois serviços usando MySQL 8.4.13:

- `principal`, acessível na porta local 3307.
- `replica`, acessível na porta local 3308.

Cada serviço usa seu próprio volume nomeado e persistente (`principal-data` e `replica-data`).
Ambos estão configurados para replicação baseada em GTID. A configuração de replicação do
MySQL, porém, não é concluída automaticamente ao iniciar os contêineres em uma instalação nova.
Siga os procedimentos do laboratório da Aula 11 para configurar a replicação; este README não
reproduz o laboratório integralmente.

Na raiz do repositório, inicie e consulte os serviços:

```powershell
cd infra
docker compose up -d
docker compose ps
docker compose exec principal mysql -u root -p
docker compose exec replica mysql -u root -p
```

O comando `docker compose up -d` inicia os serviços. A senha fixa definida no Compose é
exclusivamente didática e não deve ser usada em produção. O comando `-p` solicita a senha no
terminal.

Para verificar a replicação, conecte-se ao servidor réplica, depois de concluir a configuração da
Aula 11, e execute no cliente MySQL:

```sql
SHOW REPLICA STATUS\G
```

## Tabela pessoa e variáveis de ambiente

O esquema usado na Aula 11 contém o banco `cadastro` e a tabela `pessoa`:

| Coluna | Tipo e restrições |
| --- | --- |
| `id` | `INT`, `AUTO_INCREMENT`, `PRIMARY KEY` |
| `nome` | `VARCHAR(100)`, `NOT NULL` |
| `idade` | `INT`, `NOT NULL` |
| `email` | `VARCHAR(200)`, `NOT NULL`, `UNIQUE` |

O Compose inicia os servidores MySQL, mas não cria automaticamente esse banco ou essa tabela.
Consulte os procedimentos da Aula 11 para preparar o esquema.

As variáveis abaixo estão previstas para uma futura integração da aplicação com MySQL:

- `DB_HOST`: endereço do servidor.
- `DB_PORT`: porta do servidor.
- `DB_USER`: usuário do banco.
- `DB_PASSWORD`: senha do usuário.
- `DB_NAME`: nome do banco, `cadastro`.

Elas ainda não são consumidas pela aplicação atual. Não coloque senhas reais no repositório nem
versione arquivos `.env`.

## Executar e escolher a persistência

Na raiz do projeto, execute:

```powershell
python src/main.py
```

Atualmente, `CadastroPessoas` utiliza `RepositorioPessoasMemoria`; os dados existem apenas durante
a execução do programa. A opção de persistência MySQL será implementada nas próximas etapas e
ainda não está disponível na aplicação.

## Testes e qualidade de software

Execute os comandos na raiz do repositório:

```powershell
python -m pytest -v
python -m pylint --rcfile=.pylintrc src
python -m radon cc src -s -a
python -m pre_commit run --all-files
```

- **Pytest** executa os testes automatizados em `tests/`; requer os pacotes instalados de
  `requirements.txt`.
- **Pylint** analisa estaticamente o código em `src/` conforme `.pylintrc`; o pacote está em
  `requirements.txt`.
- **Radon** calcula a complexidade ciclomática do código. Não está em `requirements.txt` e deve ser
  instalado separadamente no ambiente, por exemplo com `python -m pip install radon`.
- **pre-commit** executa os hooks configurados para o repositório — atualmente Pylint e Pytest.
  Requer os pacotes de `requirements.txt` e a instalação dos hooks feita na seção de ambiente.

Os scripts em `selenium_tests/` são testes de login com Selenium WebDriver e Google Chrome.
