# Contribuindo com o projeto

## Padrões de código

- Utilizar nomes claros e consistentes.
- Utilizar snake_case para funções e variáveis.
- Utilizar PascalCase para classes.
- Utilizar indentação de quatro espaços.
- Limitar as linhas a 100 caracteres.
- Evitar duplicação de código.
- Manter responsabilidades claras nas funções.
- Tratar entradas inválidas adequadamente.
- Documentar funções quando suas responsabilidades não forem evidentes.
- Utilizar codificação UTF-8.

## Análise estática

Executar o PyLint utilizando a configuração do projeto:

    python -m pylint --rcfile=.pylintrc cadastroGQS.py

Os apontamentos devem ser analisados, corrigidos ou justificados.

As regras de obrigatoriedade de docstrings de módulos e funções estão temporariamente desabilitadas devido à estrutura simples do projeto.

Essa decisão deverá ser revisada conforme o sistema evoluir.

## Verificações antes do commit

1. Executar o programa.
2. Verificar as funcionalidades existentes.
3. Executar o PyLint.
4. Corrigir ou justificar os apontamentos.
5. Conferir as alterações antes do commit.

## Organização dos commits

Os commits devem ser pequenos, objetivos e descritivos.

Utilizar os seguintes prefixos:

- feat: implementação de funcionalidades.
- fix: correção de erros.
- refactor: melhorias internas sem alterar o comportamento.
- chore: configurações e manutenção do projeto.
- docs: alterações na documentação.
- test: criação ou alteração de testes.

## Ferramentas

- Python
- PyLint
- Git
