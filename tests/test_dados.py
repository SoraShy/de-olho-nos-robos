"""Testes da leitura e escrita do recorde (src/dados.py)."""

from src import dados


def test_salvar_e_carregar_recorde(tmp_path):
    caminho = tmp_path / "recorde.txt"
    dados.salvar_recorde(str(caminho), 58)
    assert dados.carregar_recorde(str(caminho)) == 58


def test_carregar_recorde_de_arquivo_inexistente(tmp_path):
    caminho = tmp_path / "nao_existe.txt"
    assert dados.carregar_recorde(str(caminho)) == 0


def test_carregar_recorde_de_arquivo_vazio(tmp_path):
    caminho = tmp_path / "recorde.txt"
    caminho.write_text("", encoding="utf-8")
    assert dados.carregar_recorde(str(caminho)) == 0


def test_carregar_recorde_com_conteudo_invalido(tmp_path):
    caminho = tmp_path / "recorde.txt"
    caminho.write_text("abc", encoding="utf-8")
    assert dados.carregar_recorde(str(caminho)) == 0


def test_atualizar_recorde_primeira_vitoria(tmp_path):
    caminho = tmp_path / "recorde.txt"
    assert dados.atualizar_recorde(str(caminho), 60) is True
    assert dados.carregar_recorde(str(caminho)) == 60


def test_atualizar_recorde_com_tempo_melhor(tmp_path):
    caminho = tmp_path / "recorde.txt"
    dados.salvar_recorde(str(caminho), 60)
    assert dados.atualizar_recorde(str(caminho), 55) is True
    assert dados.carregar_recorde(str(caminho)) == 55


def test_atualizar_recorde_com_tempo_pior_nao_salva(tmp_path):
    caminho = tmp_path / "recorde.txt"
    dados.salvar_recorde(str(caminho), 60)
    assert dados.atualizar_recorde(str(caminho), 70) is False
    assert dados.carregar_recorde(str(caminho)) == 60