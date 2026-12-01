# Proposta Inicial do Jogo

## 1. Nome provisório do jogo

**Nome:** De Olho nos Robôs

## 2. Integrante

* Nome: Yan Nicolas Silva Fraga

O trabalho está sendo desenvolvido de forma individual.

## 3. Tema escolhido

**Tema:** Robótica e automação: a colaboração entre pessoas e máquinas e a importância de supervisionar o trabalho feito por sistemas com IA.

**Como esse tema se relaciona com o jogo?**
Os robôs do jogo representam sistemas com IA que separam encomendas e fazem quase tudo sozinhos, mas de vez em quando erram. Se ninguém revisar, a encomenda errada chega ao cliente e o jogador perde uma vida. Por isso a regra principal do jogo depende da supervisão humana: o jogador precisa decidir qual robô revisar primeiro antes que o erro passe.

## 4. Tipo de jogo

**Tipo escolhido:** Simulação básica de gerenciamento, em que o jogador corre de um robô para outro revisando o trabalho antes que o erro aconteça.

## 5. Descrição geral do jogo

**Descrição:**
O jogo se passa em uma central de encomendas vista de cima. Quatro robôs ficam lado a lado, cada um com uma barra de progresso que vai enchendo enquanto ele separa um pedido. O jogador controla um supervisor que anda pela sala. De vez em quando um robô erra e fica em alerta, com um sinal de "!" ao lado do nome. Se o jogador chegar perto dele e apertar Espaço, o erro é corrigido. Se a barra encher antes disso, a encomenda errada é enviada. No topo da tela aparecem o número de encomendas concluídas, as vidas e o tempo de jogo.

Esboço da tela:

```
+------------------------------------------------------+
|  Encomendas: 7/20      Vidas: 3         Tempo: 01:24 |
|                                                      |
|   [Robô 1]    [Robô 2]    [Robô 3] !  [Robô 4]       |
|   [####    ]  [##      ]  [######  ]  [###     ]     |
|                                                      |
|                                                      |
|                  (Supervisor)                        |
+------------------------------------------------------+
```

## 6. Objetivo do jogador

**Objetivo:** Concluir 20 encomendas corretas antes de perder as 3 vidas, supervisionando os robôs para que nenhum erro seja enviado.

## 7. Regras principais

* Regra 1: O jogador começa com 3 vidas e 0 encomendas concluídas.
* Regra 2: Quatro robôs separam encomendas sozinhos, e a barra de progresso de cada um enche com o tempo.
* Regra 3: Os robôs erram de vez em quando e entram em alerta, e os erros ficam mais frequentes a cada 5 encomendas concluídas.
* Regra 4: Quando o jogador está perto de um robô em alerta, apertar Espaço corrige o erro antes que a barra encha.
* Regra 5: Se a barra enche com o robô em alerta, a encomenda errada é enviada e o jogador perde 1 vida. Se enche com o robô sem erro, ou com o erro já corrigido, conta 1 encomenda concluída.

## 8. Condição de vitória

**Condição de vitória:** O jogador vence ao concluir 20 encomendas corretas. O tempo da partida é comparado com o melhor tempo salvo, e a tela final avisa quando um novo recorde é batido.

## 9. Condição de derrota ou encerramento

**Condição de derrota ou encerramento:** A partida termina em derrota quando 3 encomendas erradas são enviadas, ou seja, quando as vidas chegam a 0. A tela final permite jogar de novo.

## 10. Elementos previstos no jogo

* Personagem ou elemento principal: o supervisor, um retângulo que o jogador move pela sala em todas as direções.
* Obstáculos ou desafios: os erros dos robôs, que surgem em momentos diferentes, e o tempo limitado de cada barra de progresso.
* Itens ou objetos de interação: os quatro robôs, que o jogador revisa ao chegar perto e apertar Espaço.
* Pontuação, vidas, tempo ou progresso: encomendas concluídas (de 20), vidas e tempo da partida no topo da tela, além da barra de progresso de cada robô.

## 11. Controles previstos

**Controles:** As setas (ou as teclas W, A, S e D) movem o supervisor. Espaço revisa o robô que estiver perto. Enter reinicia a partida na tela final e ESC fecha o jogo.

## 12. Principais dificuldades esperadas

* Dificuldade 1: Controlar o tempo de cada robô de forma independente, já que cada um tem a sua barra e o seu momento de erro.
* Dificuldade 2: Detectar quando o supervisor está perto o bastante de um robô para revisá-lo.
* Dificuldade 3: Manter o código organizado em funções, escrever os testes e usar o Git e o GitHub com commits claros.

## 13. Escopo mínimo para a entrega final

**Escopo mínimo:**
Uma sala com quatro robôs e o supervisor, que se move com as setas. As barras de progresso enchem sozinhas, os erros aparecem em momentos aleatórios e o jogador corrige com a tecla Espaço. O jogo precisa ter contagem de encomendas, vidas, tempo, aumento da frequência de erros e uma mensagem curta na tela dizendo o que aconteceu, como "Erro corrigido" ou "Encomenda errada enviada". Também terá uma tela final de vitória ou derrota com a opção de jogar de novo, e o melhor tempo de vitória será salvo em `recorde.txt`. O visual será feito só com formas simples e texto.

## 14. Possíveis melhorias, caso haja tempo

* Melhoria 1: Menu inicial com uma tela de instruções.
* Melhoria 2: Sons e animações simples ao corrigir um erro ou ao enviar uma encomenda.
* Melhoria 3: Robôs de tipos diferentes, alguns mais rápidos e outros que erram mais.

## 15. Informações complementares

* Estruturas de dados: uma lista de dicionários guarda os robôs, cada um no formato `{"nome": ..., "x": ..., "y": ..., "progresso": ..., "velocidade": ..., "em_alerta": False}`. Um dicionário guarda o estado do jogo (modo de jogo, encomendas, vidas, tempo, nível de dificuldade, erros corrigidos, erros enviados, mensagem na tela, recorde e se a partida terminou), outro dicionário guarda a posição do supervisor, e tuplas guardam cores, centros e distâncias.
* Arquivos: leitura e escrita do melhor tempo (em segundos inteiros) em `data/recorde.txt`. O arquivo `ranking.txt` do template não foi usado.
* Organização do código: o projeto segue a estrutura do template. `src/config.py` guarda as configurações; `src/funcoes.py` guarda as funções de lógica (reaproveita `calcular_pontos`, `tomar_dano`, `jogador_perdeu` e `limitar_valor` do template e acrescenta as regras dos robôs, da correção de erros, da dificuldade e do fim da partida); `src/dados.py` lê e grava o recorde; `src/sprites.py` desenha a tela; `src/jogo.py` tem o loop principal; `tests/` tem os testes.
* Testes: testes simples para as funções de lógica e para o arquivo de recorde, em `tests/test_logica.py` e `tests/test_dados.py` (veja as seções 16 e 17).
* Originalidade: o jogo foi desenvolvido por mim a partir do template da disciplina. Os recursos externos e as ferramentas de apoio utilizados estão identificados no `README.md`.

## 16. Atualização – Protótipo inicial executável (semana 2)

**O que foi implementado nesta etapa:**
* Janela do Pygame com loop principal.
* Supervisor controlado por setas ou WASD, que não sai da área da sala.
* Quatro robôs com barras de progresso independentes (cada um com a sua velocidade).
* Erros aleatórios: o robô fica vermelho e mostra o sinal "!" ao lado do nome.
* Correção do erro com a tecla Espaço quando o supervisor está perto do robô em alerta.
* Encomenda errada enviada quando a barra enche com o robô em alerta, o que tira uma vida.
* Contagem de encomendas, vidas e tempo no topo da tela, e mensagens curtas.
* Fim de partida (vitória ou derrota) e reinício com Enter.
* Testes das funções de lógica (os do template e os das regras do jogo).

**Mudanças em relação ao planejamento inicial:**
* Cada robô também guarda `"nome"` e `"velocidade"` no dicionário, para que as barras enchessem em ritmos diferentes.
* O supervisor também é um dicionário, com as chaves `"x"` e `"y"`.
* Um robô só pode entrar em alerta no começo da barra, para o jogador ter tempo de reagir. Os valores de equilíbrio dessa etapa foram ajustados na versão final (seção 17).

**Como o template foi usado:**
* Mantive a estrutura de pastas e arquivos do template.
* Reaproveitei as funções `calcular_pontos` (contar encomendas), `tomar_dano` (tirar vidas), `jogador_perdeu` (detectar a derrota) e `limitar_valor` (manter o supervisor dentro da tela).
* Mantive os testes do template e acrescentei testes para as novas funções.

## 17. Versão final (semana 3)

**O que foi acrescentado nesta etapa:**
* Regra 3: o nível de dificuldade sobe a cada 5 encomendas concluídas, e a chance de erro dos robôs aumenta a cada nível.
* Melhor tempo de vitória salvo em `data/recorde.txt` (`src/dados.py`), com aviso de novo recorde na tela final.
* Menu inicial com a explicação do jogo, do tema e dos controles (Melhoria 1 da proposta).
* Nível no topo da tela e, na tela final, erros corrigidos, erros que chegaram ao cliente e percentual de erros corrigidos.
* Testes da dificuldade, das estatísticas, da quebra de linhas dos textos e da leitura e escrita do recorde.

**Planejado e não implementado:** sons e animações (Melhoria 2) e robôs de tipos diferentes (Melhoria 3).

**Mudanças em relação ao planejamento:**
* Valores de equilíbrio ajustados após simulações de partidas: chance de erro de 15% por segundo no nível 1, mais 7% a cada nível (com teto de 55%); robôs podem errar até 85% da barra; robôs preenchem de 10% a 15% da barra por segundo; distância de revisão de 90 pixels; supervisor a 240 pixels por segundo.
* O recorde é guardado em segundos inteiros (menor é melhor), e o valor 0 significa "sem recorde".
* A função `carregar_recorde` do template passou a tratar também conteúdo inválido no arquivo.
* Os caminhos de arquivo em `config.py` partem da pasta do projeto, e o jogo continua funcionando se não conseguir gravar o recorde.
* A tela final mostra estatísticas dos erros (não estavam previstas), para deixar a relação com o tema visível.

**Integração temática verificável:**
* A regra central depende da supervisão humana: sem corrigir os erros dos robôs, a encomenda errada chega ao cliente e o jogador perde vidas.
* O jogador não consegue conferir todos os robôs ao mesmo tempo, então precisa priorizar quem revisar.
* Os erros aumentam com o nível, e a tela final mostra o resultado da supervisão (erros corrigidos e erros que passaram).

**Conceitos da disciplina utilizados:** variáveis, entrada e saída de dados, condicionais, laços, listas, dicionários, tuplas, funções, modularização, arquivos, documentação (docstrings) e testes. O `README.md` indica onde cada um aparece no código.

**Testes:** 44 testes automatizados (`python -m pytest`): 6 do template, 31 das regras do jogo (inclui o modo infinito) e 7 do arquivo de recorde.

**Dificuldades encontradas e soluções:**
* Tempo independente de cada robô: cada um tem velocidade própria e um sorteio de erro feito separadamente.
* Detectar quando o supervisor está perto: distância entre o centro do supervisor e o centro do robô.
* Testar o sorteio do erro: o valor sorteado é passado como parâmetro para `atualizar_robo`.
* Equilibrar a dificuldade: simulei partidas com jogadores automáticos de reação rápida, média e lenta e ajustei os valores no `config.py`.
* Textos longos na tela: criei a função `quebrar_linhas`, que divide o texto conforme a largura disponível e pode ser testada sem o Pygame.
* Testar a gravação do recorde: usei arquivos temporários nos testes, para não alterar o `recorde.txt` real.

## 18. Ajuste final: dificuldade e modo infinito

* **Dificuldade:** após testar o jogo, a dificuldade foi aumentada um pouco (robôs mais rápidos, erros mais frequentes e mais tardios na barra). Em simulações com jogadores automáticos, a taxa de vitória de um jogador de reação rápida caiu de cerca de 98% para 75%, a de um jogador de reação intermediária, de cerca de 93% para 57%, e a de um jogador mais lento, de cerca de 80% para 33%, sem tornar o jogo impossível.
* **Modo infinito:** novo modo, listado no menu abaixo do modo de 20 encomendas. Não tem meta nem recorde: a partida termina quando as 3 vidas acabam. O nível sobe a cada 5 encomendas e a chance de erro cresce até um teto (`CHANCE_ERRO_MAXIMA`). É um modo só para brincar e não afeta as regras do modo normal.
* **Voltar ao menu:** na tela final, a tecla M leva ao menu, para trocar de modo sem fechar o jogo.
* **Código:** o estado da partida ganhou o campo `"modo"`. As funções `criar_estado`, `criar_partida`, `verificar_fim` e `calcular_chance_erro` passaram a tratar o modo infinito, e foi criada a função `formatar_encomendas`. A tela inicial, o topo da tela e a tela final se adaptam ao modo escolhido.