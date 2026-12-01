import os

# Configurações centrais do jogo (tela, cores e caminhos de arquivos).
LARGURA_TELA = 800
ALTURA_TELA = 600
FPS = 60

TITULO_JOGO = "De Olho nos Robôs"

BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
CINZA = (212, 212, 212)

# Os caminhos partem da pasta do projeto, então o jogo funciona
# mesmo se for executado de outra pasta.
PASTA_RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CAMINHO_RECORDE = os.path.join(PASTA_RAIZ, "data", "recorde.txt")
CAMINHO_SPRITES = os.path.join(PASTA_RAIZ, "assets", "imagens", "spritesheet.bmp")

# ---------------------------------------------------------------------
# Configurações do jogo De Olho nos Robôs
# ---------------------------------------------------------------------
DT_MAXIMO = 0.05  # evita saltos grandes se o jogo travar por um instante

# --- Cores ---
COR_FUNDO = (30, 34, 44)
COR_HUD = (20, 22, 30)
COR_ROBO = (70, 110, 170)
COR_ROBO_ALERTA = (200, 70, 60)
COR_BARRA_FUNDO = (60, 64, 76)
COR_BARRA = (90, 200, 120)
COR_SUPERVISOR = (240, 200, 60)
COR_DESTAQUE = (255, 255, 120)

# --- Modos de jogo ---
MODO_NORMAL = "normal"  # conclua 20 encomendas
MODO_INFINITO = "infinito"  # sem meta: dura até as vidas acabarem

# --- Regras da partida ---
VIDAS_INICIAIS = 3
META_ENCOMENDAS = 20
DANO_POR_ERRO = 1  # vidas perdidas quando uma encomenda errada é enviada

# --- Dificuldade (Regra 3: os erros ficam mais frequentes) ---
ENCOMENDAS_POR_NIVEL = 5  # a cada 5 encomendas concluídas, sobe 1 nível
CHANCE_ERRO_BASE = 0.15  # chance de erro por segundo, por robô, no nível 0
AUMENTO_CHANCE_POR_NIVEL = 0.07  # quanto a chance sobe a cada nível
CHANCE_ERRO_MAXIMA = 0.55  # teto da chance de erro (importa no modo infinito)

# --- Robôs ---
NUM_ROBOS = 4
ROBO_LARGURA = 130
ROBO_ALTURA = 90
ROBO_Y = 180
BARRA_ALTURA = 14
VEL_MIN = 0.10  # fração da barra preenchida por segundo
VEL_MAX = 0.15
LIMITE_PARA_ERRO = 0.85  # depois disso o robô não erra mais (dá tempo de reagir)

# --- Supervisor ---
SUPERVISOR_TAM = 40
VEL_SUPERVISOR = 240  # pixels por segundo
HUD_ALTURA = 60
DISTANCIA_REVISAO = 90  # distância (centro a centro) para revisar um robô

# --- Mensagens e textos ---
DURACAO_MENSAGEM = 1.5  # segundos
LARGURA_PARAGRAFO = 700  # largura máxima dos textos longos