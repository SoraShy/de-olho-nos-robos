from src import config, funcoes
from src.funcoes import calcular_pontos, jogador_perdeu, limitar_valor


def test_calcular_pontos():
    """Deve somar corretamente os pontos atuais com os pontos ganhos."""
    assert calcular_pontos(10, 5) == 15


def test_jogador_perdeu_com_zero_vidas():
    """Deve indicar derrota quando o total de vidas chega a zero."""
    assert jogador_perdeu(0) is True


def test_jogador_nao_perdeu_com_vidas():
    """Nao deve indicar derrota quando o jogador ainda tem vidas."""
    assert jogador_perdeu(3) is False


def test_limitar_valor_abaixo_do_minimo():
    """Deve retornar o limite minimo quando o valor informado for menor."""
    assert limitar_valor(-5, 0, 100) == 0


def test_limitar_valor_acima_do_maximo():
    """Deve retornar o limite maximo quando o valor informado for maior."""
    assert limitar_valor(150, 0, 100) == 100


def test_limitar_valor_dentro_do_intervalo():
    """Deve manter o valor original quando ele ja estiver no intervalo."""
    assert limitar_valor(50, 0, 100) == 50


# ----------------------------------------------------------------------
# Testes das funções do jogo De Olho nos Robôs
# ----------------------------------------------------------------------
def criar_robo(progresso=0.0, velocidade=0.1, em_alerta=False):
    """Cria um robô de teste com valores controlados."""
    return {
        "nome": "Robô teste",
        "x": 100,
        "y": 180,
        "progresso": progresso,
        "velocidade": velocidade,
        "em_alerta": em_alerta,
    }


def test_barra_avanca_com_o_tempo():
    robo = criar_robo(progresso=0.0, velocidade=0.1)
    funcoes.atualizar_robo(robo, 1.0, 0.0, 0.99)
    assert abs(robo["progresso"] - 0.1) < 1e-9


def test_encomenda_correta_quando_barra_enche_sem_erro():
    robo = criar_robo(progresso=0.95, velocidade=0.1)
    resultado = funcoes.atualizar_robo(robo, 1.0, 0.0, 0.99)
    assert resultado == "correta"
    assert robo["progresso"] == 0.0


def test_encomenda_errada_quando_barra_enche_em_alerta():
    robo = criar_robo(progresso=0.95, velocidade=0.1, em_alerta=True)
    resultado = funcoes.atualizar_robo(robo, 1.0, 0.0, 0.99)
    assert resultado == "errada"
    assert robo["em_alerta"] is False


def test_robo_entra_em_alerta_quando_o_sorteio_e_baixo():
    robo = criar_robo(progresso=0.1)
    funcoes.atualizar_robo(robo, 0.1, 1.0, 0.0)
    assert robo["em_alerta"] is True


def test_robo_nao_erra_depois_do_limite():
    robo = criar_robo(progresso=config.LIMITE_PARA_ERRO + 0.1, velocidade=0.0)
    funcoes.atualizar_robo(robo, 0.1, 1.0, 0.0)
    assert robo["em_alerta"] is False


def test_corrigir_erro_com_supervisor_perto():
    estado = funcoes.criar_estado()
    robo = criar_robo(em_alerta=True)
    supervisor = {"x": robo["x"] + 45, "y": robo["y"] + 100}
    assert funcoes.corrigir_erro(estado, [robo], supervisor) is True
    assert robo["em_alerta"] is False


def test_corrigir_erro_com_supervisor_longe():
    estado = funcoes.criar_estado()
    robo = criar_robo(em_alerta=True)
    supervisor = {"x": 700, "y": 550}
    assert funcoes.corrigir_erro(estado, [robo], supervisor) is False
    assert robo["em_alerta"] is True


def test_supervisor_fica_dentro_da_tela():
    supervisor = {"x": 0, "y": 100}
    funcoes.mover_supervisor(supervisor, 1, 1, 100)
    assert supervisor["x"] == config.LARGURA_TELA - config.SUPERVISOR_TAM
    assert supervisor["y"] == config.ALTURA_TELA - config.SUPERVISOR_TAM


def test_derrota_quando_as_vidas_acabam():
    estado = funcoes.criar_estado()
    estado["vidas"] = 0
    funcoes.verificar_fim(estado)
    assert estado["terminou"] is True
    assert estado["venceu"] is False


def test_vitoria_ao_atingir_a_meta():
    estado = funcoes.criar_estado()
    estado["encomendas"] = config.META_ENCOMENDAS
    funcoes.verificar_fim(estado)
    assert estado["terminou"] is True
    assert estado["venceu"] is True


def test_jogador_venceu():
    assert funcoes.jogador_venceu(config.META_ENCOMENDAS) is True
    assert funcoes.jogador_venceu(config.META_ENCOMENDAS - 1) is False


def test_encomenda_errada_tira_uma_vida_e_conta_o_erro():
    estado = funcoes.criar_estado()
    robo = criar_robo(progresso=0.99, velocidade=0.5, em_alerta=True)
    funcoes.atualizar_jogo(estado, [robo], 0.1)
    assert estado["vidas"] == config.VIDAS_INICIAIS - config.DANO_POR_ERRO
    assert estado["erros_enviados"] == 1


def test_formatar_tempo():
    assert funcoes.formatar_tempo(84.7) == "01:24"
    assert funcoes.formatar_tempo(5) == "00:05"

def test_encomenda_correta_aumenta_o_contador():
    estado = funcoes.criar_estado()
    robo = criar_robo(progresso=0.99, velocidade=0.5)
    funcoes.atualizar_jogo(estado, [robo], 0.1)
    assert estado["encomendas"] == 1
    assert estado["vidas"] == config.VIDAS_INICIAIS


def test_corrigir_erro_conta_erro_corrigido():
    estado = funcoes.criar_estado()
    robo = criar_robo(em_alerta=True)
    supervisor = {"x": robo["x"] + 45, "y": robo["y"] + 70}
    funcoes.corrigir_erro(estado, [robo], supervisor)
    assert estado["erros_corrigidos"] == 1


# ----------------------------------------------------------------------
# Dificuldade (Regra 3), desempenho, recorde e textos
# ----------------------------------------------------------------------
def test_calcular_nivel_sobe_a_cada_cinco_encomendas():
    assert funcoes.calcular_nivel(0) == 0
    assert funcoes.calcular_nivel(4) == 0
    assert funcoes.calcular_nivel(5) == 1
    assert funcoes.calcular_nivel(19) == 3


def test_chance_de_erro_aumenta_com_o_nivel():
    assert funcoes.calcular_chance_erro(0) == config.CHANCE_ERRO_BASE
    assert funcoes.calcular_chance_erro(3) > funcoes.calcular_chance_erro(1)


def test_nivel_sobe_durante_o_jogo():
    estado = funcoes.criar_estado()
    estado["encomendas"] = 10
    funcoes.atualizar_jogo(estado, [], 0.1)
    assert estado["nivel"] == 2


def test_eh_novo_recorde():
    assert funcoes.eh_novo_recorde(50, 0) is True  # ainda não havia recorde
    assert funcoes.eh_novo_recorde(50, 60) is True  # tempo menor é melhor
    assert funcoes.eh_novo_recorde(60, 60) is False
    assert funcoes.eh_novo_recorde(70, 60) is False


def test_percentual_erros_corrigidos():
    assert funcoes.percentual_erros_corrigidos(0, 0) is None
    assert funcoes.percentual_erros_corrigidos(5, 0) == 100
    assert funcoes.percentual_erros_corrigidos(1, 1) == 50
    assert funcoes.percentual_erros_corrigidos(0, 4) == 0


def test_formatar_recorde():
    assert funcoes.formatar_recorde(0) == "--:--"
    assert funcoes.formatar_recorde(75) == "01:15"


def medir_dez_por_letra(texto):
    """Medidor falso para os testes: cada letra tem 10 de largura."""
    return len(texto) * 10


def test_quebrar_linhas_divide_o_texto():
    linhas = funcoes.quebrar_linhas("aaa bbb ccc ddd", medir_dez_por_letra, 80)
    assert linhas == ["aaa bbb", "ccc ddd"]


def test_quebrar_linhas_texto_curto_fica_em_uma_linha():
    linhas = funcoes.quebrar_linhas("oi tudo bem", medir_dez_por_letra, 500)
    assert linhas == ["oi tudo bem"]


def test_quebrar_linhas_palavra_maior_que_a_largura():
    linhas = funcoes.quebrar_linhas("abcdefghij kk", medir_dez_por_letra, 50)
    assert linhas == ["abcdefghij", "kk"]

# ----------------------------------------------------------------------
# Modo infinito
# ----------------------------------------------------------------------
def test_estado_comeca_no_modo_normal_por_padrao():
    assert funcoes.criar_estado()["modo"] == config.MODO_NORMAL


def test_criar_partida_no_modo_infinito():
    estado, robos, supervisor = funcoes.criar_partida(config.MODO_INFINITO)
    assert estado["modo"] == config.MODO_INFINITO


def test_modo_infinito_nao_termina_ao_chegar_na_meta():
    estado = funcoes.criar_estado(config.MODO_INFINITO)
    estado["encomendas"] = config.META_ENCOMENDAS + 10
    funcoes.verificar_fim(estado)
    assert estado["terminou"] is False


def test_modo_infinito_termina_quando_as_vidas_acabam():
    estado = funcoes.criar_estado(config.MODO_INFINITO)
    estado["encomendas"] = 30
    estado["vidas"] = 0
    funcoes.verificar_fim(estado)
    assert estado["terminou"] is True
    assert estado["venceu"] is False


def test_modo_infinito_continua_contando_encomendas_depois_da_meta():
    estado = funcoes.criar_estado(config.MODO_INFINITO)
    estado["encomendas"] = config.META_ENCOMENDAS
    robo = criar_robo(progresso=0.99, velocidade=0.5)
    funcoes.atualizar_jogo(estado, [robo], 0.1)
    assert estado["encomendas"] == config.META_ENCOMENDAS + 1
    assert estado["terminou"] is False


def test_chance_de_erro_tem_teto():
    assert funcoes.calcular_chance_erro(1000) == config.CHANCE_ERRO_MAXIMA


def test_formatar_encomendas_por_modo():
    normal = funcoes.criar_estado(config.MODO_NORMAL)
    normal["encomendas"] = 7
    infinito = funcoes.criar_estado(config.MODO_INFINITO)
    infinito["encomendas"] = 7
    assert funcoes.formatar_encomendas(normal) == f"7/{config.META_ENCOMENDAS}"
    assert funcoes.formatar_encomendas(infinito) == "7"