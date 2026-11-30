# Guia de contribuição

Este guia descreve o fluxo para contribuir com o Cadastro de Pessoas sem alterar seus
comportamentos ou padrões de forma acidental. Os requisitos de execução, configuração do MySQL e
comandos detalhados estão no [README.md](README.md).

## Preparar o ambiente

Use Python, instale as dependências do projeto, ative o ambiente virtual e instale os hooks do
pre-commit conforme a seção **Ambiente Python** do README. A instalação de RADON é separada e
descrita na seção **Testes e ferramentas de qualidade**.

## Verificar o repositório

Antes de começar, confira a branch, as alterações locais e os commits recentes:

```powershell
git status
git branch
git log --oneline -5
```

Preserve alterações preexistentes de outros trabalhos. Antes de preparar arquivos, verifique o
diff e inclua somente o que pertence à contribuição.

## Padrões de código

- Mantenha responsabilidades claras e prefira mudanças pequenas e verificáveis.
- Siga a configuração existente em `.pylintrc`; não desative regras para contornar falhas.
- Use UTF-8, indentação de quatro espaços e limite de 100 caracteres por linha.
- Use `PascalCase` para classes, `snake_case` para funções e variáveis, e `camelCase` para métodos,
  conforme a configuração atual do Pylint e os padrões já usados no projeto.
- Preserve os nomes e contratos públicos existentes quando uma alteração não exigir sua mudança.
- Atualize a documentação relacionada quando o comportamento ou o procedimento documentado mudar.

## Verificações locais

Execute os testes automatizados e as verificações a partir da raiz do repositório:

```powershell
python -B -m pytest -v
python -m pylint --rcfile=.pylintrc src
python -m radon cc src -s -a
python -m pre_commit run --all-files
```

Use um banco de testes isolado para os testes MySQL opcionais; consulte no README as variáveis
`TESTE_DB_*` e os cuidados para não executar testes de escrita em dados de produção. RADON precisa
ser instalado separadamente. Os hooks configurados no pre-commit executam Pylint e Pytest.

Instale os hooks uma vez no clone local:

```powershell
python -m pre_commit install
```

Corrija falhas e execute novamente as verificações antes de abrir o Pull Request. Não ignore hooks
para contornar erros.

## Branches e commits

Crie uma branch a partir da branch principal atualizada, usando um nome curto que indique o escopo:

```powershell
git switch main
git pull --ff-only
git switch -c docs/atualiza-instrucoes
```

Use mensagens de commit com um dos prefixos abaixo, seguido de uma descrição objetiva:

- `feat`: nova funcionalidade.
- `fix`: correção.
- `refactor`: refatoração sem mudança intencional de comportamento.
- `chore`: manutenção ou configuração.
- `docs`: documentação.
- `test`: testes.

Exemplo: `docs: atualiza instrucoes de execucao`.

## Publicar e abrir um Pull Request

Revise o estado e o diff, prepare apenas os arquivos pertinentes e publique a branch:

```powershell
git status
git diff
git add <arquivos-pertinentes>
git diff --cached
git commit -m "docs: descricao objetiva"
git push -u origin docs/atualiza-instrucoes
```

No GitHub, abra um Pull Request da branch de trabalho para `main`. Descreva o objetivo, as
alterações e as verificações executadas; informe limitações ou testes que não puderam ser
realizados. Não inclua credenciais, dados pessoais reais ou outros segredos na descrição, nos
commits ou nos arquivos.

## Revisão e integração

Revise se a mudança atende ao objetivo, preserva os contratos e comportamentos existentes, mantém
a documentação relacionada atualizada e passa pelos testes e ferramentas configurados. Atenda aos
comentários de revisão e solicite nova revisão após ajustes relevantes.

Antes da integração, são obrigatórios: revisão e aprovação conforme as regras do repositório,
verificações automatizadas aprovadas e diff final revisado. Integre o Pull Request à `main` pelo
GitHub somente depois de cumprir esses requisitos. Não faça merge local de alterações ainda não
revisadas.
