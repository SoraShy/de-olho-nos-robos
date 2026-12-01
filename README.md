# De Olho nos Robôs

Projeto final da disciplina de Introdução a Algoritmos, desenvolvido com Python e Pygame.
Tema: **Inteligência Artificial no Cotidiano: Aplicações e Uso Responsável**.

## Integrante

- Yan Nicolas Silva Fraga (trabalho individual)

## Repositório

- GitHub: https://github.com/SoraShy/de-olho-nos-robos

## Descrição do jogo

O jogo se passa em uma central de encomendas vista de cima. Quatro robôs com IA separam
pedidos sozinhos, e a barra de progresso de cada um enche com o tempo. De vez em quando um
robô erra e entra em alerta, com a cor vermelha e um sinal de "!" ao lado do nome. O jogador
controla um supervisor humano: precisa chegar perto do robô em alerta e corrigir o erro antes
que a barra encha. Se a encomenda errada for enviada, o jogador perde uma vida.

## Uso responsável da IA no jogo

O tema define a regra principal do jogo, e não só o visual:

- Os robôs representam sistemas de IA que fazem quase todo o trabalho sozinhos, mas **erram**.
- Sem **supervisão humana**, o erro passa despercebido e chega ao cliente (o jogador perde uma vida).
- O jogador precisa decidir qual robô revisar primeiro, porque não dá para conferir todos ao
  mesmo tempo. A automação ajuda, mas a revisão por pessoas continua sendo necessária.
- Quanto mais encomendas são concluídas, mais os robôs erram, e mais atenta precisa ser a supervisão.
- Na tela final, o jogo mostra quantos erros foram corrigidos, quantos chegaram ao cliente e o
  percentual de erros que o jogador conseguiu interceptar.

**Como verificar:** deixe o jogador parado e os robôs erram, e em poucos segundos as 3 vidas
acabam. Supervisionando com atenção, é possível vencer.

## Objetivo do jogador

Concluir 20 encomendas corretas antes de perder as 3 vidas.

## Modos de jogo

- **Modo normal:** concluir 20 encomendas corretas antes de perder as 3 vidas. Tem vitória, derrota
  e recorde de tempo.
- **Modo infinito:** sem meta, só para brincar. A partida dura até as 3 vidas acabarem, e os robôs
  erram cada vez mais (até um teto). Mostra quantas encomendas foram concluídas, mas não tem recorde.

## Regras

- O jogador começa com 3 vidas e 0 encomendas concluídas.
- Quatro robôs separam encomendas sozinhos; a barra de cada um enche com o tempo, em ritmos diferentes.
- Os robôs erram de vez em quando e entram em alerta (cor vermelha e sinal "!").
- Com o supervisor perto de um robô em alerta, a tecla Espaço corrige o erro.
- Barra cheia com o robô em alerta: a encomenda errada é enviada e o jogador perde 1 vida.
- Barra cheia sem erro (ou com o erro já corrigido): conta 1 encomenda concluída.
- A cada 5 encomendas concluídas, o nível sobe e os robôs passam a errar com mais frequência.
- Modo normal: vitória com 20 encomendas concluídas; derrota com 0 vidas.
- Modo infinito: não há vitória; a partida termina quando as vidas chegam a 0.

## Indicadores de desempenho

- No topo da tela: encomendas concluídas (de 20, no modo normal), vidas, nível e tempo da partida.
- Barra de progresso de cada robô e mensagens curtas ("Erro corrigido", "Encomenda errada enviada!").
- Na tela final: erros corrigidos, erros que chegaram ao cliente, percentual de erros corrigidos
  e melhor tempo.
- **Recorde (modo normal):** em caso de vitória, o tempo é comparado com o melhor tempo salvo em
  `data/recorde.txt`. A tela final avisa quando um novo recorde é batido.

## Controles

- Setas ou W, A, S, D: mover o supervisor
- Espaço: corrigir o erro do robô em alerta que estiver perto
- No menu: 1 ou Enter para o modo normal, 2 para o modo infinito
- Na tela final: Enter para jogar de novo, M para voltar ao menu
- ESC: sair do jogo

## Estrutura do projeto

- `main.py`: ponto de entrada da aplicação.
- `src/config.py`: configurações centrais (tela, cores, caminhos de arquivos, regras e dificuldade).
- `src/funcoes.py`: funções de lógica, sem Pygame. Inclui as funções do template
  (`calcular_pontos`, `tomar_dano`, `jogador_perdeu`, `limitar_valor`) e as regras do jogo.
- `src/dados.py`: leitura e escrita do recorde em arquivo.
- `src/sprites.py`: desenho dos elementos na tela (formas simples e texto). Mantém a
  `pegar_sprite` do template, que não foi necessária neste jogo.
- `src/jogo.py`: loop principal, leitura do teclado e telas do jogo.
- `data/recorde.txt`: melhor tempo de vitória, em segundos (arquivo vazio = sem recorde).
- `assets/`: pasta do template (o jogo não usa imagens, fontes nem sons externos).
- `tests/test_logica.py` e `tests/test_dados.py`: testes automatizados.
- `docs/proposta.MD`: proposta do jogo e registro das etapas.
- `.gitignore`: arquivos que não devem ir para o repositório (como `__pycache__`).

## Como executar o projeto

```
git clone https://github.com/SoraShy/de-olho-nos-robos.git
cd de-olho-nos-robos
pip install -r requirements.txt
python main.py
```

Requer Python 3 e Pygame 2 (instalado pelo `requirements.txt`).

No Windows, se o comando `pip` não for reconhecido, use `python -m pip install -r requirements.txt`.

**Se a instalação do `pygame` falhar:** isso pode acontecer em versões muito novas do Python
(por exemplo, a 3.15), para as quais o `pygame` ainda não tem pacote pronto. Nesse caso, instale
o `pygame-ce`, uma versão mantida pela comunidade que se usa do mesmo jeito (`import pygame`):

```
pip install pygame-ce pytest
```

Não instale o `pygame` e o `pygame-ce` ao mesmo tempo.

## Como executar os testes

```
python -m pytest
```

Os testes cobrem as funções do template, a barra de progresso, os erros dos robôs, a correção,
o movimento, a vitória e a derrota, a dificuldade por nível, o modo infinito, as estatísticas de
erros, a quebra de linhas dos textos e a leitura e escrita do recorde (inclusive arquivo
inexistente, vazio e inválido).

## Conceitos da disciplina utilizados

| Conceito | Onde aparece |
|---|---|
| Variáveis, entrada e saída | teclado (entrada), tela do Pygame e arquivo de recorde (saída) |
| Condicionais | `atualizar_robo`, `verificar_fim`, `eh_novo_recorde`, `tratar_eventos` |
| Laços | loop principal em `executar`; `for` sobre os robôs em `atualizar_jogo` |
| Listas | lista de robôs; listas de textos do menu |
| Dicionários | robô, estado da partida, supervisor e fontes |
| Tuplas | cores, centros e distâncias |
| Funções e modularização | `config`, `funcoes`, `dados`, `sprites` e `jogo`, cada um com uma responsabilidade |
| Arquivos | `recorde.txt`, em `dados.py` |
| Documentação | docstrings em todas as funções do jogo |
| Testes | `tests/` |

## Decisões técnicas

- A lógica do jogo (`funcoes.py`) fica separada do desenho (`sprites.py`) e do loop (`jogo.py`).
  A lógica não usa o Pygame, o que permite testá-la sem abrir janela.
- O tempo de cada robô é independente: cada um tem a sua velocidade e a sua barra.
- O sorteio do erro é passado como parâmetro para `atualizar_robo`, o que permite testar essa
  regra com valores controlados.
- O movimento usa o tempo entre quadros (`dt`), então a velocidade não depende do computador.
- Um robô só pode errar nos primeiros 85% da barra, para o jogador ter tempo de reagir.
- A chance de erro tem um teto, para o modo infinito não ficar impossível de uma hora para outra.
- A dificuldade foi ajustada com simulações de partidas, para o jogo ser desafiador, mas possível.
- O recorde é o melhor tempo de vitória, guardado em segundos inteiros. Menor é melhor.
- Os caminhos dos arquivos partem da pasta do projeto, e o jogo continua funcionando se não
  conseguir gravar o recorde.

## Estado do projeto

- [x] Jogo completo: menu, partida, vitória e derrota, reinício
- [x] Erros mais frequentes a cada 5 encomendas
- [x] Melhor tempo salvo em arquivo
- [x] Indicadores de desempenho e estatísticas de erros na tela final
- [x] Testes das funções de lógica e do arquivo de recorde
- [x] Modo infinito (só para brincar)
- [ ] Possíveis melhorias: sons, animações e robôs de tipos diferentes

## Recursos externos e ferramentas de apoio

- Base do projeto: template da disciplina, `ICEI-PUC-Minas-PPL-CDIA/IntroAlgs_pygame_template` (GitHub).
- Biblioteca: [Pygame](https://www.pygame.org/). Em versões muito novas do Python, pode-se usar o
  [pygame-ce](https://pyga.me/), versão mantida pela comunidade e compatível.
- Imagens, sons e fontes: nenhum recurso externo. O visual usa formas simples e a fonte padrão
  que acompanha o Pygame.
- Ferramenta de IA generativa (Claude, da Anthropic): usada como apoio na escrita do código,
  dos testes e da documentação deste projeto.