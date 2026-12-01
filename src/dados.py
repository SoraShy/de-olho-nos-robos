"""Leitura e escrita do recorde (melhor tempo de vitória) em arquivo texto.

O tempo é guardado em segundos inteiros. O valor 0 significa que ainda
não existe recorde.
"""

from src.funcoes import eh_novo_recorde


def salvar_recorde(caminho_arquivo, pontuacao):
    """Salva a pontuação recorde em arquivo texto."""
    with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
        arquivo.write(str(pontuacao))


def carregar_recorde(caminho_arquivo):
    """Carrega o recorde salvo; retorna 0 se não existir valor válido."""
    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()

            if conteudo == "":
                return 0

            return int(conteudo)

    except FileNotFoundError:
        return 0

    except ValueError:
        return 0


def atualizar_recorde(caminho_arquivo, tempo_segundos):
    """Salva o tempo se ele for o melhor até agora.

    Retorna True quando um novo recorde foi salvo.
    """
    recorde_atual = carregar_recorde(caminho_arquivo)
    if eh_novo_recorde(tempo_segundos, recorde_atual):
        salvar_recorde(caminho_arquivo, tempo_segundos)
        return True
    return False