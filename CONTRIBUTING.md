# Como contribuir

## Verificar o estado do repositório

Antes de começar, confira a branch atual, as alterações locais e os commits recentes:

```powershell
git status
git branch
git log --oneline -5
```

## Branch, commits e hooks do pre-commit

Crie uma branch apropriada para a mudança:

```powershell
git switch -c feature/nome-da-mudanca
```

Use nomes que indiquem o tipo e o assunto da mudança. Siga os padrões de código do projeto e as
regras de `.pylintrc`:

- Use `snake_case` para funções e variáveis, `camelCase` para métodos e `PascalCase` para classes.
- Use quatro espaços para indentação e limite as linhas a 100 caracteres.
- Mantenha responsabilidades claras, evite duplicação e use codificação UTF-8.
- As regras do Pylint para docstrings de módulos e funções estão temporariamente desabilitadas no
  `.pylintrc` devido à estrutura atual do projeto; essa decisão deve ser revisada conforme o
  sistema evoluir.

Use mensagens de commit com prefixo que descreva a alteração:

- `feat`: novas funcionalidades.
- `fix`: correções.
- `refactor`: refatorações.
- `chore`: configurações e manutenção.
- `docs`: documentação.
- `test`: testes.

Os hooks instalados com `python -m pre_commit install` executam as verificações configuradas no
repositório antes dos commits. Corrija eventuais falhas e rode novamente as verificações antes de
concluir o commit; não ignore os hooks para contornar uma falha.

Cada commit deve representar uma alteração verificável. Não inclua dados reais de pessoas nem
arquivos gerados automaticamente pelo Python no repositório. Registre decisões relevantes no
histórico e preserve o comportamento existente durante refatorações.

## Testes e Pylint

Execute os testes automatizados e a análise estática a partir da raiz:

```powershell
python -m pytest -v
python -m pylint --rcfile=.pylintrc src
```

O Pytest verifica os testes em `tests/`. O Pylint aponta problemas estáticos de estilo e código em
`src/`, conforme `.pylintrc`. Para ambiente, Docker, MySQL e comandos adicionais de qualidade,
consulte o [README.md](README.md).

## Publicar a branch e abrir o Pull Request

Revise o que será enviado, prepare somente os arquivos pertinentes, crie o commit e publique a
branch:

```powershell
git status
git diff
git add <arquivos-pertinentes>
git diff --cached
git commit -m "tipo: descricao"
git push -u origin feature/nome-da-mudanca
```

No GitHub, abra um Pull Request da branch publicada para `main`. Descreva o objetivo e o escopo da
mudança, registre as verificações realizadas e inclua informações que ajudem a revisão.

## Revisar e integrar à branch principal

Revise o Pull Request verificando se a implementação corresponde ao objetivo, se os testes e as
verificações de qualidade passaram e se a documentação relacionada está atualizada. Responda aos
comentários e faça os ajustes necessários. Após a aprovação e a conclusão das verificações exigidas
pelo projeto, integre o Pull Request à branch `main` pelo GitHub.

Consulte o [README.md](README.md) para as instruções de ambiente Python, execução, Docker e MySQL,
evitando duplicar esses procedimentos neste documento.
