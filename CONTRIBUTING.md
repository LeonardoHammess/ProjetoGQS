# Contribuindo com o projeto

## Antes de iniciar

- Verificar a branch atual.
- Verificar o estado do repositório com git status.
- Trabalhar em uma branch apropriada para a alteração.

## Estrutura do projeto

- src/main.py: interface de console e execução.
- src/pessoa.py: representação dos dados de uma pessoa.
- src/cadastro.py: gerenciamento das pessoas cadastradas.
- src/repositorio_pessoas.py: contrato abstrato de armazenamento.
- src/repositorio_pessoas_memoria.py: armazenamento em memória.
- tests/: testes automatizados com PyTest.
- selenium_tests/: testes de login com Selenium.
- docs/checklist.md: checklist de inspeção.

## Padrões de código

- Utilizar snake_case para funções e variáveis.
- Utilizar camelCase para métodos.
- Utilizar PascalCase para classes.
- Utilizar quatro espaços de indentação.
- Limitar as linhas a 100 caracteres.
- Manter responsabilidades claras.
- Evitar duplicação de código.
- Utilizar codificação UTF-8.

## Análise estática

As regras de obrigatoriedade de docstrings de módulos e funções estão temporariamente desabilitadas no `.pylintrc` devido à estrutura simples do projeto.

Essa decisão deverá ser revisada conforme o sistema evoluir.

## Antes de realizar um commit

1. Executar o programa:

    python src/main.py

2. Executar os testes:

    python -m pytest -q

3. Conferir as alterações:

    git status
    git diff

4. Executar as análises:

    python -m pylint --rcfile=.pylintrc src tests selenium_tests
    python -m radon cc src -s
    python -m pre_commit run --all-files

5. Corrigir ou justificar os apontamentos.
6. Realizar um commit com uma mensagem objetiva.

## Organização dos commits

- feat: novas funcionalidades.
- fix: correção de erros.
- refactor: melhorias internas.
- chore: configurações e manutenção.
- docs: alterações na documentação.
- test: criação ou alteração de testes.

## Convenções

- Cada commit deve representar uma alteração verificável.
- Não incluir dados reais de pessoas no repositório.
- Registrar decisões relevantes no histórico Git.
- Não versionar arquivos gerados automaticamente pelo Python.
- Preservar o comportamento existente durante refatorações.
