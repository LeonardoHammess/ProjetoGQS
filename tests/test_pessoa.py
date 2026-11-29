"""Testes unitários da classe Pessoa."""

from pessoa import Pessoa


def test_alterar_idade():
    # PREPARAR
    pessoa = Pessoa("Ana", 20, "ana@example.com")

    # EXECUTAR
    pessoa.setIdade(21)

    # VERIFICAR
    assert pessoa.getIdade() == 21
