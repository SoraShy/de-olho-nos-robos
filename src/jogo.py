"""Loop principal do jogo De Olho nos Robôs."""

import pygame

from src import config, dados, funcoes, sprites


def ler_direcao(teclas):
    """Lê as teclas de movimento e retorna (dx, dy), cada um valendo -1, 0 ou 1."""
    dx = 0
    dy = 0
    if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:
        dx -= 1
    if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]:
        dx += 1
    if teclas[pygame.K_UP] or teclas[pygame.K_w]:
        dy -= 1
    if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:
        dy += 1
    return dx, dy


def criar_nova_partida(modo):
    """Cria uma partida nova no modo escolhido e carrega o recorde salvo em arquivo."""
    estado, robos, supervisor = funcoes.criar_partida(modo)
    estado["recorde"] = dados.carregar_recorde(config.CAMINHO_RECORDE)
    return estado, robos, supervisor


def finalizar_partida(estado):
    """Chamada uma vez, quando a partida acaba: salva o recorde se for o caso."""
    if not estado["venceu"]:
        return
    tempo = int(estado["tempo"])
    try:
        estado["novo_recorde"] = dados.atualizar_recorde(config.CAMINHO_RECORDE, tempo)
    except OSError:
        estado["novo_recorde"] = False  # não foi possível gravar o arquivo
    if estado["novo_recorde"]:
        estado["recorde"] = tempo


def tratar_eventos(estado, robos, supervisor, em_menu):
    """Processa os eventos do Pygame.

    Retorna uma destas ações:
    - "sair", "repetir" (mesmo modo de novo), "menu" ou "continuar";
    - o nome de um modo (config.MODO_NORMAL ou config.MODO_INFINITO), quando
      o jogador escolhe o modo no menu.
    """
    acao = "continuar"
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            acao = "sair"
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_ESCAPE:
                acao = "sair"
            elif em_menu:
                if evento.key in (pygame.K_1, pygame.K_RETURN):
                    acao = config.MODO_NORMAL
                elif evento.key == pygame.K_2:
                    acao = config.MODO_INFINITO
            elif estado["terminou"]:
                if evento.key == pygame.K_RETURN:
                    acao = "repetir"
                elif evento.key == pygame.K_m:
                    acao = "menu"
            elif evento.key == pygame.K_SPACE:
                funcoes.corrigir_erro(estado, robos, supervisor)
    return acao


def executar():
    """Inicia o Pygame e roda o loop principal até o jogador sair."""
    pygame.init()
    tela = pygame.display.set_mode((config.LARGURA_TELA, config.ALTURA_TELA))
    pygame.display.set_caption(config.TITULO_JOGO)
    relogio = pygame.time.Clock()
    fontes = sprites.criar_fontes()

    modo = config.MODO_NORMAL
    estado, robos, supervisor = criar_nova_partida(modo)
    em_menu = True
    rodando = True

    while rodando:
        dt = min(relogio.tick(config.FPS) / 1000, config.DT_MAXIMO)

        acao = tratar_eventos(estado, robos, supervisor, em_menu)
        if acao == "sair":
            rodando = False
        elif acao in (config.MODO_NORMAL, config.MODO_INFINITO):
            modo = acao
            estado, robos, supervisor = criar_nova_partida(modo)
            em_menu = False
        elif acao == "repetir":
            estado, robos, supervisor = criar_nova_partida(modo)
        elif acao == "menu":
            estado, robos, supervisor = criar_nova_partida(modo)
            em_menu = True

        if not em_menu and not estado["terminou"]:
            dx, dy = ler_direcao(pygame.key.get_pressed())
            funcoes.mover_supervisor(supervisor, dx, dy, dt)
            funcoes.atualizar_jogo(estado, robos, dt)
            if estado["terminou"]:
                finalizar_partida(estado)

        if em_menu:
            sprites.desenhar_menu(tela, fontes, estado)
        else:
            sprites.desenhar_tela(tela, fontes, estado, robos, supervisor)
        pygame.display.flip()

    pygame.quit()