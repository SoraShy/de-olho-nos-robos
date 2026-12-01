import math
import random

from src import config


def calcular_pontos(pontos_atual, pontos_ganhos):
    """Soma os pontos ganhos à pontuação atual."""
    return pontos_atual + pontos_ganhos


def tomar_dano(vida_atual, dano):
    """Reduz a vida atual com base no dano recebido."""
    return vida_atual - dano


def jogador_perdeu(vidas):
    """Indica se o jogador ficou sem vidas."""
    return vidas <= 0


def limitar_valor(valor, minimo, maximo):
    """Mantém um valor dentro do intervalo [minimo, maximo]."""
    if valor < minimo:
        return minimo
    if valor > maximo:
        return maximo
    return valor


def verificar_colisao(retangulo_1, retangulo_2):
    """Verifica sobreposição entre dois retângulos do Pygame."""
    return retangulo_1.colliderect(retangulo_2)


# ======================================================================
# Funções do jogo De Olho nos Robôs (sem Pygame, para facilitar os testes)
# ======================================================================


def jogador_venceu(encomendas):
    """Indica se o jogador concluiu a meta de encomendas corretas."""
    return encomendas >= config.META_ENCOMENDAS


# ---------------------------------------------------------------- criação
def criar_robos():
    """Cria a lista com os robôs, cada um representado por um dicionário."""
    robos = []
    espaco = config.LARGURA_TELA // config.NUM_ROBOS
    for i in range(config.NUM_ROBOS):
        centro_x = espaco * i + espaco // 2
        robo = {
            "nome": f"Robô {i + 1}",
            "x": centro_x - config.ROBO_LARGURA // 2,
            "y": config.ROBO_Y,
            "progresso": random.uniform(0.0, 0.5),
            "velocidade": random.uniform(config.VEL_MIN, config.VEL_MAX),
            "em_alerta": False,
        }
        robos.append(robo)
    return robos


def criar_estado(modo=config.MODO_NORMAL):
    """Cria o dicionário com o estado geral da partida."""
    return {
        "modo": modo,
        "encomendas": 0,
        "vidas": config.VIDAS_INICIAIS,
        "tempo": 0.0,
        "nivel": 0,
        "erros_corrigidos": 0,
        "erros_enviados": 0,
        "mensagem": "",
        "tempo_mensagem": 0.0,
        "terminou": False,
        "venceu": False,
        "recorde": 0,
        "novo_recorde": False,
    }


def criar_supervisor():
    """Cria o supervisor, posicionado na parte de baixo da sala."""
    return {
        "x": config.LARGURA_TELA // 2 - config.SUPERVISOR_TAM // 2,
        "y": config.ALTURA_TELA - 140,
    }


def criar_partida(modo=config.MODO_NORMAL):
    """Cria tudo o que é necessário para começar uma partida nova."""
    return criar_estado(modo), criar_robos(), criar_supervisor()


# ------------------------------------------------------------ movimentação
def mover_supervisor(supervisor, dx, dy, dt):
    """Move o supervisor. dx e dy valem -1, 0 ou 1 (direção das teclas)."""
    if dx != 0 and dy != 0:
        dx *= 0.7071  # na diagonal, não anda mais rápido
        dy *= 0.7071
    x = supervisor["x"] + dx * config.VEL_SUPERVISOR * dt
    y = supervisor["y"] + dy * config.VEL_SUPERVISOR * dt
    supervisor["x"] = limitar_valor(x, 0, config.LARGURA_TELA - config.SUPERVISOR_TAM)
    supervisor["y"] = limitar_valor(
        y, config.HUD_ALTURA, config.ALTURA_TELA - config.SUPERVISOR_TAM
    )


# --------------------------------------------------------------- distâncias
def calcular_distancia(ponto_a, ponto_b):
    """Distância entre dois pontos (tuplas x, y)."""
    return math.hypot(ponto_a[0] - ponto_b[0], ponto_a[1] - ponto_b[1])


def centro_supervisor(supervisor):
    """Retorna o centro do supervisor como tupla (x, y)."""
    metade = config.SUPERVISOR_TAM / 2
    return (supervisor["x"] + metade, supervisor["y"] + metade)


def centro_robo(robo):
    """Retorna o centro do robô como tupla (x, y)."""
    return (robo["x"] + config.ROBO_LARGURA / 2, robo["y"] + config.ROBO_ALTURA / 2)


def esta_perto(supervisor, robo):
    """Diz se o supervisor está perto o bastante para revisar o robô."""
    distancia = calcular_distancia(centro_supervisor(supervisor), centro_robo(robo))
    return distancia <= config.DISTANCIA_REVISAO


def encontrar_robo_em_alerta_proximo(supervisor, robos):
    """Retorna o robô em alerta mais próximo do supervisor (ou None)."""
    escolhido = None
    menor_distancia = config.DISTANCIA_REVISAO
    for robo in robos:
        if not robo["em_alerta"]:
            continue
        distancia = calcular_distancia(centro_supervisor(supervisor), centro_robo(robo))
        if distancia <= menor_distancia:
            escolhido = robo
            menor_distancia = distancia
    return escolhido


# ------------------------------------------------------------- dificuldade
def calcular_nivel(encomendas):
    """Calcula o nível de dificuldade: sobe 1 a cada 5 encomendas concluídas."""
    return encomendas // config.ENCOMENDAS_POR_NIVEL


def calcular_chance_erro(nivel):
    """Chance de erro por segundo de cada robô, que cresce com o nível.

    Existe um teto, para o modo infinito não ficar impossível de uma hora para outra.
    """
    chance = config.CHANCE_ERRO_BASE + config.AUMENTO_CHANCE_POR_NIVEL * nivel
    return min(chance, config.CHANCE_ERRO_MAXIMA)


# ------------------------------------------------------------------ regras
def atualizar_robo(robo, dt, chance_erro, sorteio):
    """Avança a barra de um robô e decide se ele erra.

    `sorteio` é um número entre 0 e 1 (passado de fora para facilitar testes).
    Retorna "correta" ou "errada" quando a encomenda termina, senão None.
    """
    robo["progresso"] += robo["velocidade"] * dt

    pode_errar = not robo["em_alerta"] and robo["progresso"] < config.LIMITE_PARA_ERRO
    if pode_errar and sorteio < chance_erro * dt:
        robo["em_alerta"] = True

    if robo["progresso"] >= 1.0:
        resultado = "errada" if robo["em_alerta"] else "correta"
        robo["progresso"] = 0.0
        robo["em_alerta"] = False
        return resultado
    return None


def definir_mensagem(estado, texto):
    """Mostra uma mensagem curta na tela por alguns segundos."""
    estado["mensagem"] = texto
    estado["tempo_mensagem"] = config.DURACAO_MENSAGEM


def atualizar_mensagem(estado, dt):
    """Faz a mensagem sumir depois de passar o tempo dela."""
    if estado["tempo_mensagem"] > 0:
        estado["tempo_mensagem"] -= dt
        if estado["tempo_mensagem"] <= 0:
            estado["mensagem"] = ""


def corrigir_erro(estado, robos, supervisor):
    """Tenta corrigir o erro de um robô próximo. Retorna True se conseguiu."""
    robo = encontrar_robo_em_alerta_proximo(supervisor, robos)
    if robo is None:
        definir_mensagem(estado, "Nenhum erro por perto")
        return False
    robo["em_alerta"] = False
    estado["erros_corrigidos"] += 1
    definir_mensagem(estado, "Erro corrigido")
    return True


def verificar_fim(estado):
    """Marca o fim da partida quando as vidas acabam ou a meta é atingida.

    No modo infinito não existe meta: a partida só termina quando as vidas acabam.
    """
    if jogador_perdeu(estado["vidas"]):
        estado["vidas"] = 0
        estado["terminou"] = True
        estado["venceu"] = False
    elif estado["modo"] == config.MODO_NORMAL and jogador_venceu(estado["encomendas"]):
        estado["terminou"] = True
        estado["venceu"] = True


def atualizar_jogo(estado, robos, dt):
    """Atualiza tempo, nível, robôs, encomendas, vidas e mensagens em um quadro."""
    if estado["terminou"]:
        return
    estado["tempo"] += dt
    estado["nivel"] = calcular_nivel(estado["encomendas"])
    chance_erro = calcular_chance_erro(estado["nivel"])
    for robo in robos:
        resultado = atualizar_robo(robo, dt, chance_erro, random.random())
        if resultado == "correta":
            estado["encomendas"] = calcular_pontos(estado["encomendas"], 1)
            definir_mensagem(estado, "Encomenda correta enviada")
        elif resultado == "errada":
            estado["vidas"] = tomar_dano(estado["vidas"], config.DANO_POR_ERRO)
            estado["erros_enviados"] += 1
            definir_mensagem(estado, "Encomenda errada enviada!")
    verificar_fim(estado)
    atualizar_mensagem(estado, dt)


# ------------------------------------------- desempenho, recorde e textos
def eh_novo_recorde(tempo_segundos, recorde_atual):
    """Diz se o tempo é um novo recorde (menor é melhor; 0 = sem recorde ainda)."""
    return recorde_atual == 0 or tempo_segundos < recorde_atual


def percentual_erros_corrigidos(corrigidos, enviados):
    """Percentual (0 a 100) dos erros dos robôs que o jogador corrigiu.

    Retorna None quando nenhum erro aconteceu.
    """
    total = corrigidos + enviados
    if total == 0:
        return None
    return round(corrigidos * 100 / total)


def formatar_tempo(segundos):
    """Converte segundos em texto no formato MM:SS."""
    total = int(segundos)
    return f"{total // 60:02d}:{total % 60:02d}"


def formatar_encomendas(estado):
    """Texto das encomendas concluídas: "7/20" no modo normal, "7" no infinito."""
    if estado["modo"] == config.MODO_NORMAL:
        return f"{estado['encomendas']}/{config.META_ENCOMENDAS}"
    return str(estado["encomendas"])


def formatar_recorde(recorde):
    """Texto do recorde: o tempo em MM:SS, ou "--:--" se ainda não houver recorde."""
    if recorde == 0:
        return "--:--"
    return formatar_tempo(recorde)


def quebrar_linhas(texto, medir_largura, largura_maxima):
    """Divide um texto em linhas que cabem na largura máxima.

    `medir_largura` é uma função que recebe um texto e devolve a largura dele.
    """
    linhas = []
    atual = ""
    for palavra in texto.split():
        tentativa = f"{atual} {palavra}".strip()
        if atual == "" or medir_largura(tentativa) <= largura_maxima:
            atual = tentativa
        else:
            linhas.append(atual)
            atual = palavra
    if atual:
        linhas.append(atual)
    return linhas