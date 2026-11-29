# Cadastro de Pessoas

## Descrição

Aplicação de console para cadastrar, consultar, alterar, listar e analisar pessoas. Os dados são
mantidos em memória pelo repositório, sem persistência entre execuções.

## Objetivo acadêmico

Projeto desenvolvido para a disciplina de Gestão da Qualidade de Software. O trabalho exercita
refatoração incremental, orientação a objetos, testes automatizados, análise estática e verificações
automatizadas antes dos commits.

## Estrutura do projeto

```text
ProjetoGQS/
├── docs/
│   └── checklist.md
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

O checklist de inspeção está em [docs/checklist.md](docs/checklist.md).

## Tecnologias utilizadas

- Python para a aplicação.
- PyTest para os testes unitários.
- PyLint para análise estática.
- pre-commit para executar verificações antes dos commits.
- Selenium WebDriver e Google Chrome para os testes de login.
- Radon para análise de complexidade, conforme as instruções do CONTRIBUTING.md. Radon não está
  listado em requirements.txt.

## Ambiente virtual no Windows

Na raiz do projeto, crie o ambiente virtual:

```powershell
python -m venv .venv
```

Ative-o no PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

No Prompt de Comando, a ativação é:

```bat
.\.venv\Scripts\activate.bat
```

## Instalação das dependências

Com o ambiente virtual ativado:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Executar a aplicação

Na raiz do projeto:

```powershell
python src/main.py
```

## Testes e análise estática

Executar os testes automatizados:

```powershell
python -m pytest -q
```

Executar o PyLint:

```powershell
python -m pylint --rcfile=.pylintrc src tests selenium_tests
```

Os scripts Selenium estão em `selenium_tests/` e utilizam o Google Chrome.

## pre-commit

Instalar os hooks do projeto:

```powershell
python -m pre_commit install
```

Executar manualmente todos os hooks:

```powershell
python -m pre_commit run --all-files
```
