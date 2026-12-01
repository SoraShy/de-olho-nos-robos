import pygame

from src import config, funcoes


def pegar_sprite(local_arquivo, x, y, width, height, scale=1):
    """Corta um único elemento de uma spritesheet BMP e remove o fundo."""

    # 1. Carrega o BMP e usa .convert() (sem alpha) para otimizar a velocidade
    sheet = pygame.image.load(local_arquivo).convert()

    # 2. Cria uma superfície padrão para o recorte (não precisa de SRCALPHA aqui)
    image = pygame.Surface((width, height))

    # 3. Copia o pedaço da folha BMP para a nossa nova imagem
    image.blit(sheet, (0, 0), (x, y, width, height))

    # 4. CONFIGURAÇÃO DA TRANSPARÊNCIA (O segredo para o BMP)
    # Pegamos a cor do pixel no canto superior esquerdo (0,0) do recorte,
    # assumindo que o fundo do seu sprite começa ali.
    cor_do_fundo = image.get_at((0, 0))

    # Dizemos ao Pygame para ignorar essa cor específica na hora de desenhar
    image.set_colorkey(cor_do_fundo)

    # 5. Aplica o redimensionamento, se houver
    if scale != 1:
        novo_largura = int(width * scale)
        novo_altura = int(height * scale)
        image = pygame.transform.scale(image, (novo_largura, novo_altura))

    return image


# ======================================================================
# Desenho dos elementos do jogo De Olho nos Robôs (formas simples e texto)
# ======================================================================

SUBTITULO_MENU = "IA no cotidiano: os robôs ajudam, mas precisam de supervisão humana."

INSTRUCOES_MENU = [
    "Os robôs separam as encomendas sozinhos, mas às vezes erram.",
    "Quando um robô fica vermelho com um \"!\", chegue perto dele e aperte "
    "Espaço para corrigir o erro.",
    "Se a barra encher com o erro, a encomenda errada chega ao cliente e "
    "você perde 1 das 3 vidas.",
    "A cada 5 encomendas, os robôs passam a errar com mais frequência.",
]

OPCOES_MENU = [
    "1 ou Enter: Modo normal - conclua 20 encomendas",
    "2: Modo infinito - sem meta, vale até as vidas acabarem (só para brincar)",
]


def criar_fontes():
    """Cria as fontes usadas no jogo (fonte padrão do Pygame)."""
    return {
        "pequena": pygame.font.Font(None, 22),
        "normal": pygame.font.Font(None, 30),
        "grande": pygame.font.Font(None, 64),
    }


def desenhar_texto(tela, fonte, texto, posicao, cor=config.BRANCO):
    """Desenha um texto com o canto superior esquerdo em `posicao`."""
    imagem = fonte.render(texto, True, cor)
    tela.blit(imagem, posicao)


def desenhar_texto_centralizado(tela, fonte, texto, centro_x, y, cor=config.BRANCO):
    """Desenha um texto centralizado horizontalmente em `centro_x`."""
    imagem = fonte.render(texto, True, cor)
    tela.blit(imagem, (centro_x - imagem.get_width() // 2, y))


def desenhar_paragrafo(tela, fonte, texto, centro_x, y, cor=config.BRANCO):
    """Desenha um texto longo centralizado, quebrando em linhas se precisar.

    Retorna a posição y logo abaixo do texto, para o próximo item.
    """
    linhas = funcoes.quebrar_linhas(
        texto, lambda parte: fonte.size(parte)[0], config.LARGURA_PARAGRAFO
    )
    for linha in linhas:
        desenhar_texto_centralizado(tela, fonte, linha, centro_x, y, cor)
        y += fonte.get_linesize()
    return y


def desenhar_hud(tela, fontes, estado):
    """Desenha o painel do topo: encomendas, vidas, nível e tempo."""
    pygame.draw.rect(tela, config.COR_HUD, (0, 0, config.LARGURA_TELA, config.HUD_ALTURA))
    textos = [
        f"Encomendas: {funcoes.formatar_encomendas(estado)}",
        f"Vidas: {estado['vidas']}",
        f"Nível: {estado['nivel'] + 1}",
        f"Tempo: {funcoes.formatar_tempo(estado['tempo'])}",
    ]
    coluna = config.LARGURA_TELA // len(textos)
    for i, texto in enumerate(textos):
        centro_x = coluna * i + coluna // 2
        desenhar_texto_centralizado(tela, fontes["normal"], texto, centro_x, 20)


def desenhar_robo(tela, fontes, robo, perto):
    """Desenha um robô, o sinal de alerta (!) e a barra de progresso."""
    x = int(robo["x"])
    y = int(robo["y"])
    corpo = pygame.Rect(x, y, config.ROBO_LARGURA, config.ROBO_ALTURA)
    cor = config.COR_ROBO_ALERTA if robo["em_alerta"] else config.COR_ROBO
    pygame.draw.rect(tela, cor, corpo, border_radius=8)
    if perto:
        pygame.draw.rect(tela, config.COR_DESTAQUE, corpo, width=4, border_radius=8)

    nome = fontes["normal"].render(robo["nome"], True, config.BRANCO)
    tela.blit(nome, (x + 10, y + 12))
    if robo["em_alerta"]:
        desenhar_texto(
            tela, fontes["grande"], "!", (x + 20 + nome.get_width(), y + 4), config.COR_DESTAQUE
        )

    barra_y = y + config.ROBO_ALTURA + 10
    pygame.draw.rect(
        tela, config.COR_BARRA_FUNDO, (x, barra_y, config.ROBO_LARGURA, config.BARRA_ALTURA)
    )
    largura = int(config.ROBO_LARGURA * robo["progresso"])
    pygame.draw.rect(tela, config.COR_BARRA, (x, barra_y, largura, config.BARRA_ALTURA))


def desenhar_supervisor(tela, supervisor):
    """Desenha o supervisor (um retângulo amarelo)."""
    retangulo = pygame.Rect(
        int(supervisor["x"]), int(supervisor["y"]), config.SUPERVISOR_TAM, config.SUPERVISOR_TAM
    )
    pygame.draw.rect(tela, config.COR_SUPERVISOR, retangulo, border_radius=6)
    pygame.draw.rect(tela, config.BRANCO, retangulo, width=2, border_radius=6)


def desenhar_rodape(tela, fontes, estado):
    """Desenha a mensagem de feedback e a lembrança dos controles."""
    centro = config.LARGURA_TELA // 2
    if estado["mensagem"]:
        desenhar_texto_centralizado(
            tela, fontes["normal"], estado["mensagem"], centro, config.ALTURA_TELA - 70
        )
    ajuda = "Setas/WASD: mover   |   Espaço: corrigir erro   |   ESC: sair"
    desenhar_texto_centralizado(
        tela, fontes["pequena"], ajuda, centro, config.ALTURA_TELA - 28, config.CINZA
    )


def desenhar_menu(tela, fontes, estado):
    """Desenha a tela inicial, com a explicação do jogo e a escolha do modo."""
    tela.fill(config.COR_FUNDO)
    centro = config.LARGURA_TELA // 2

    desenhar_texto_centralizado(tela, fontes["grande"], config.TITULO_JOGO, centro, 40)
    y = desenhar_paragrafo(
        tela, fontes["normal"], SUBTITULO_MENU, centro, 110, config.COR_DESTAQUE
    )

    y += 20
    for instrucao in INSTRUCOES_MENU:
        y = desenhar_paragrafo(tela, fontes["normal"], instrucao, centro, y)
        y += 8

    y += 14
    for opcao in OPCOES_MENU:
        y = desenhar_paragrafo(tela, fontes["normal"], opcao, centro, y, config.COR_DESTAQUE)
        y += 8

    melhor = f"Melhor tempo no modo normal: {funcoes.formatar_recorde(estado['recorde'])}"
    desenhar_texto_centralizado(tela, fontes["pequena"], melhor, centro, y + 10, config.CINZA)

    controles = "Setas/WASD: mover   |   Espaço: corrigir erro   |   ESC: sair"
    desenhar_texto_centralizado(
        tela, fontes["pequena"], controles, centro, config.ALTURA_TELA - 28, config.CINZA
    )


def desenhar_fim(tela, fontes, estado):
    """Desenha a tela de fim de partida por cima do jogo."""
    cobertura = pygame.Surface((config.LARGURA_TELA, config.ALTURA_TELA), pygame.SRCALPHA)
    cobertura.fill((*config.PRETO, 215))
    tela.blit(cobertura, (0, 0))

    centro = config.LARGURA_TELA // 2
    if estado["venceu"]:
        titulo = "Vitória!"
        licao = "As encomendas chegaram certas porque alguém conferiu o trabalho dos robôs."
    else:
        titulo = "Fim de jogo"
        licao = "Sem supervisão, os erros dos robôs chegaram aos clientes."

    desenhar_texto_centralizado(tela, fontes["grande"], titulo, centro, 110)
    y = desenhar_paragrafo(tela, fontes["normal"], licao, centro, 190)

    y += 20
    resumo = (
        f"Encomendas: {funcoes.formatar_encomendas(estado)}     "
        f"Tempo: {funcoes.formatar_tempo(estado['tempo'])}"
    )
    desenhar_texto_centralizado(tela, fontes["normal"], resumo, centro, y)

    erros = (
        f"Erros corrigidos: {estado['erros_corrigidos']}     "
        f"Erros que chegaram ao cliente: {estado['erros_enviados']}"
    )
    desenhar_texto_centralizado(tela, fontes["normal"], erros, centro, y + 35)

    percentual = funcoes.percentual_erros_corrigidos(
        estado["erros_corrigidos"], estado["erros_enviados"]
    )
    if percentual is None:
        texto_percentual = "Nenhum robô errou nesta partida."
    else:
        texto_percentual = f"Você corrigiu {percentual}% dos erros dos robôs."
    desenhar_texto_centralizado(tela, fontes["normal"], texto_percentual, centro, y + 70)

    if estado["modo"] == config.MODO_INFINITO:
        desenhar_texto_centralizado(
            tela, fontes["normal"], "Modo infinito: sem recorde, só para brincar.", centro, y + 120
        )
    elif estado["novo_recorde"]:
        desenhar_texto_centralizado(
            tela, fontes["normal"], "Novo recorde!", centro, y + 120, config.COR_DESTAQUE
        )
    else:
        melhor = f"Melhor tempo: {funcoes.formatar_recorde(estado['recorde'])}"
        desenhar_texto_centralizado(tela, fontes["normal"], melhor, centro, y + 120)

    desenhar_texto_centralizado(
        tela, fontes["normal"], "Enter: jogar de novo   |   M: menu   |   ESC: sair", centro,
        config.ALTURA_TELA - 70, config.COR_DESTAQUE,
    )


def desenhar_tela(tela, fontes, estado, robos, supervisor):
    """Desenha um quadro completo da partida."""
    tela.fill(config.COR_FUNDO)
    for robo in robos:
        perto = funcoes.esta_perto(supervisor, robo)
        desenhar_robo(tela, fontes, robo, perto)
    desenhar_supervisor(tela, supervisor)
    desenhar_hud(tela, fontes, estado)
    desenhar_rodape(tela, fontes, estado)
    if estado["terminou"]:
        desenhar_fim(tela, fontes, estado)